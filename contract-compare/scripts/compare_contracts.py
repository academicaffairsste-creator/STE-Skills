#!/usr/bin/env python3
"""So sánh 2 phiên bản hợp đồng theo điều khoản (khi đối tác sửa mà không bật theo dõi thay đổi).

Cách làm:
1. Đọc .docx (đoạn văn + bảng, đúng thứ tự), .txt, .md; tách thành Phần mở đầu, từng Điều,
   các khoản/đoạn trong Điều và Phần ký.
2. Căn cặp Điều cũ - Điều mới theo NỘI DUNG + tiêu đề (không chỉ theo số Điều), nên phát hiện được:
   Điều thêm, Điều xoá, Điều di chuyển, Điều bị đánh lại số (do chèn/xoá Điều khác).
3. Trong mỗi cặp Điều: so từng khoản, rồi từng câu, rồi từng từ ([-chữ xoá-]{+chữ thêm+}).
   Tham chiếu "Điều x"/"khoản x.y" được quy đổi theo bảng đánh lại số trước khi so, nên chỉ báo
   khi tham chiếu thật sự đổi (hoặc bị trỏ sai sau khi đánh lại số).
4. Phát hiện khoản bị chuyển sang vị trí khác; nhận diện riêng thay đổi số tiền, ngày, %, thời hạn
   và các từ khoá nhạy cảm (phải/có thể, bằng văn bản, ngày làm việc, tự động gia hạn...).
5. Gán mã TĐ-01, TĐ-02... Xuất JSON (-j) và bảng markdown khung (-o) để Claude điền 3 cột
   Ảnh hưởng tới bên mình | Mức độ | Đề xuất.

Mặc định bỏ qua khác biệt chỉ do khoảng trắng, kiểu dấu nháy, chữ in đậm/nghiêng (markdown).

Cách dùng:
    python compare_contracts.py ban_cu.docx ban_moi.docx -j thay_doi.json -o bang_khung.md
    python compare_contracts.py v1.md v2.md --ignore-case --max-cell 400
Mã thoát: 0 = chạy xong (kể cả khi có thay đổi), 1 = lỗi đọc file.
"""
import argparse
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

ART_RE = re.compile(r"^(?:Điều|ĐIỀU|Article|ARTICLE)\s+(\d+)\s*[.:\-–]?\s*(.*)$")
SIGN_RE = re.compile(r"^(ĐẠI DIỆN BÊN|ĐẠI DIỆN CÁC BÊN|BÊN BÁN\s*$|BÊN MUA\s*$|BÊN A\s*$|FOR AND ON BEHALF)", re.I)
CLAUSE_NUM_RE = re.compile(r"^(\d+(?:\.\d+)+|\d+)[.)]?\s+(?=\S)")
SENT_SPLIT_RE = re.compile(r"(?<=[.;!?])\s+(?=[A-ZĐÀ-Ỹ(\"“0-9a-zđ])")
MONEY_RE = re.compile(r"\d{1,3}(?:[.,]\d{3})+(?:[.,]\d+)?\s*(?:đồng|VNĐ|VND|USD|đ\b)?|\d+\s*(?:đồng|VNĐ|VND|USD)")
PERCENT_RE = re.compile(r"\d+(?:[.,]\d+)?\s*%")
DATE_RE = re.compile(r"\b\d{1,2}/\d{1,2}/\d{4}\b")
DURATION_RE = re.compile(r"\b(\d+)\s*(?:\([^)]{1,30}\)\s*)?(ngày làm việc|ngày|tháng|năm|tuần|giờ)\b", re.I)
REF_RE = re.compile(r"\b(Điều|khoản|Khoản|mục|Mục)\s+(\d+)((?:\.\d+)*)")
KEYWORDS = [
    "phải", "có thể", "có quyền", "không được", "bằng văn bản", "ngày làm việc", "và/hoặc",
    "tự động gia hạn", "đơn phương", "bồi thường", "phạt", "miễn trừ", "không chịu trách nhiệm",
    "toàn bộ", "bất kỳ", "trọng tài", "Tòa án", "Toà án", "không giới hạn", "tối đa", "chậm nhất",
    "kể từ ngày", "không hủy ngang", "không huỷ ngang", "độc quyền", "bảo lãnh", "tạm ứng",
]


# ---------------------------------------------------------------- đọc file
def read_lines(path: Path):
    suf = path.suffix.lower()
    if suf == ".docx":
        try:
            from docx import Document
        except ImportError:
            sys.exit("Cần cài python-docx để đọc .docx: pip install python-docx")
        doc = Document(str(path))
        lines = []
        body = doc.element.body
        for el in body.iterchildren():
            tag = el.tag.rsplit("}", 1)[-1]
            if tag == "p":
                text = "".join(t.text or "" for t in el.iter() if t.tag.endswith("}t"))
                lines.append(text)
            elif tag == "tbl":
                for tr in el.iter():
                    if not tr.tag.endswith("}tr"):
                        continue
                    cells = []
                    for tc in tr.iterchildren():
                        if tc.tag.endswith("}tc"):
                            cells.append(" ".join("".join(t.text or "" for t in p.iter() if t.tag.endswith("}t"))
                                                  for p in tc.iter() if p.tag.endswith("}p")).strip())
                    lines.append("| " + " | ".join(cells) + " |")
        return lines
    if suf in (".txt", ".md", ".markdown", ""):
        return path.read_text(encoding="utf-8-sig").splitlines()
    sys.exit(f"Chưa hỗ trợ định dạng {suf}. Hãy chuyển sang .docx, .txt hoặc .md (PDF: trích văn bản trước).")


def clean_line(line: str) -> str:
    s = unicodedata.normalize("NFC", line).strip()
    if re.match(r"^\|?\s*:?-{2,}", s) and set(s) <= set("|-: "):
        return ""  # dòng kẻ bảng markdown
    s = re.sub(r"^#{1,6}\s+", "", s)
    s = re.sub(r"^[-*+]\s+", "", s)
    s = s.replace("**", "").replace("__", "")
    s = re.sub(r"(?<!\w)\*(\S[^*]*?)\*(?!\w)", r"\1", s)
    if s.startswith("|"):
        cells = [c.strip() for c in s.strip("|").split("|")]
        s = "| " + " | ".join(cells) + " |"
    return s


def norm(s: str, ignore_case=False) -> str:
    s = unicodedata.normalize("NFC", s)
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'").replace("–", "-")
    s = s.replace("hoá", "hóa").replace("Hoá", "Hóa").replace("toà", "tòa").replace("Toà", "Tòa") \
         .replace("huỷ", "hủy").replace("thoả", "thỏa").replace("khoẻ", "khỏe")
    s = re.sub(r"\s+", " ", s).strip()
    return s.lower() if ignore_case else s


# ---------------------------------------------------------------- tách cấu trúc
class Para:
    def __init__(self, text, idx):
        self.text = text
        m = CLAUSE_NUM_RE.match(text)
        self.num = m.group(1) if m and not text.startswith("|") else None
        self.body = text[m.end():] if self.num else text
        self.idx = idx


class Article:
    def __init__(self, key, number, title, order):
        self.key, self.number, self.title, self.order = key, number, title, order
        self.paras = []

    @property
    def label(self):
        if self.key == "MO_DAU":
            return "Phần mở đầu"
        if self.key == "KY":
            return "Phần ký"
        return f"Điều {self.number}"

    def full_label(self):
        return f"{self.label}. {self.title}".strip(". ") if self.number else self.label


def parse(lines):
    arts = [Article("MO_DAU", None, "", 0)]
    in_sign = False
    for raw in lines:
        s = clean_line(raw)
        if not s:
            continue
        m = ART_RE.match(s)
        if m and not in_sign:
            arts.append(Article(f"D{m.group(1)}_{len(arts)}", int(m.group(1)), m.group(2).strip(), len(arts)))
            continue
        if SIGN_RE.match(s) and not in_sign and len(arts) > 1:
            in_sign = True
            arts.append(Article("KY", None, "", len(arts)))
        cur = arts[-1]
        cur.paras.append(Para(s, len(cur.paras)))
    return arts


# ---------------------------------------------------------------- tiện ích so khớp
def ratio(a: str, b: str) -> float:
    if not a and not b:
        return 1.0
    return SequenceMatcher(None, a.split(), b.split(), autojunk=False).ratio()


def apply_ref_map(text, art_map):
    if not art_map:
        return text

    def rep(m):
        word, main, sub = m.group(1), int(m.group(2)), m.group(3)
        if word.lower() == "điều" or (word.lower() in ("khoản", "mục") and sub):
            return f"{word} {art_map.get(main, main)}{sub}"
        return m.group(0)
    return REF_RE.sub(rep, text)


def word_diff(a: str, b: str) -> str:
    ta, tb = a.split(), b.split()
    out = []
    for op, i1, i2, j1, j2 in SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if op == "equal":
            seg = ta[i1:i2]
            if len(seg) > 12:
                seg = seg[:5] + ["…"] + seg[-5:]
            out.append(" ".join(seg))
        if op in ("delete", "replace"):
            out.append("[-" + " ".join(ta[i1:i2]) + "-]")
        if op in ("insert", "replace"):
            out.append("{+" + " ".join(tb[j1:j2]) + "+}")
    return " ".join(x for x in out if x)


def word_ops(a: str, b: str):
    """Trả về danh sách (đoạn chữ, nhãn) với nhãn None / 'del' / 'ins' - dùng cho redline."""
    ta, tb = re.sub(r"\s+", " ", a).split(" "), re.sub(r"\s+", " ", b).split(" ")
    out = []
    for op, i1, i2, j1, j2 in SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if op == "equal":
            out.append((" ".join(ta[i1:i2]), None))
        if op in ("delete", "replace"):
            out.append((" ".join(ta[i1:i2]), "del"))
        if op in ("insert", "replace"):
            out.append((" ".join(tb[j1:j2]), "ins"))
    return out


def extract_numbers(text):
    return {
        "Số tiền": sorted(re.sub(r"\s+", " ", x).strip() for x in MONEY_RE.findall(text)),
        "Tỷ lệ %": sorted(x.replace(" ", "") for x in PERCENT_RE.findall(text)),
        "Ngày": sorted(DATE_RE.findall(text)),
        "Thời hạn": sorted(f"{n} {u.lower()}" for n, u in DURATION_RE.findall(text)),
    }


def number_changes(old, new):
    res = []
    no, nn = extract_numbers(old), extract_numbers(new)
    for kind in no:
        if no[kind] != nn[kind]:
            res.append({"loai": kind, "cu": no[kind], "moi": nn[kind]})
    return res


def keyword_changes(old, new):
    res = []
    lo, ln = old.lower(), new.lower()
    for kw in KEYWORDS:
        k = kw.lower()
        a, b = lo.count(k), ln.count(k)
        if a != b:
            res.append(f"'{kw}': {a} → {b}")
    return res


def split_sentences(text):
    parts = [p.strip() for p in SENT_SPLIT_RE.split(text) if p.strip()]
    return parts or [text]


# ---------------------------------------------------------------- so sánh
class Comparer:
    def __init__(self, old_arts, new_arts, ignore_case=False, max_cell=300):
        self.old, self.new = old_arts, new_arts
        self.ic, self.max_cell = ignore_case, max_cell
        self.changes = []
        self.merged = []  # danh sách đoạn: {"segments": [(text, tag)], "heading": bool, "ids": [...]}

    # ---- căn cặp Điều
    def match_articles(self):
        pairs = {}
        fixed = [("MO_DAU", "MO_DAU"), ("KY", "KY")]
        for ko, kn in fixed:
            o = next((a for a in self.old if a.key == ko), None)
            n = next((a for a in self.new if a.key == kn), None)
            if o and n:
                pairs[o.order] = n.order
        olds = [a for a in self.old if a.number is not None]
        news = [a for a in self.new if a.number is not None]
        cand = []
        for o in olds:
            ob = norm(" ".join(p.body for p in o.paras), self.ic)
            for n in news:
                nb = norm(" ".join(p.body for p in n.paras), self.ic)
                tr = ratio(norm(o.title, True), norm(n.title, True))
                br = ratio(ob, nb)
                score = 0.35 * tr + 0.65 * br
                if score >= 0.45 or (tr >= 0.99 and br >= 0.25):
                    cand.append((score, o.order, n.order))
        used_o, used_n = set(pairs), set(pairs.values())
        for score, oo, nn in sorted(cand, reverse=True):
            if oo in used_o or nn in used_n:
                continue
            pairs[oo] = nn
            used_o.add(oo)
            used_n.add(nn)
        return pairs

    def new_change(self, **kw):
        cid = f"TĐ-{len(self.changes) + 1:02d}"
        old, new = kw.get("ban_cu", ""), kw.get("ban_moi", "")
        ch = {"id": cid, "vi_tri": kw["vi_tri"], "loai": kw["loai"], "ban_cu": old, "ban_moi": new,
              "chi_tiet": kw.get("chi_tiet", ""), "so_lieu": number_changes(kw.get("so_sanh_cu", old), new),
              "tu_khoa": keyword_changes(kw.get("so_sanh_cu", old), new)}
        extra = [s["loai"] for s in ch["so_lieu"]]
        if extra and ch["loai"] in ("Sửa câu chữ", "Di chuyển khoản"):
            ch["loai"] = ch["loai"] + "; Đổi " + ", ".join(e.lower() if e != "Tỷ lệ %" else "tỷ lệ %" for e in extra)
        self.changes.append(ch)
        return cid

    def run(self):
        pairs = self.match_articles()
        inv = {v: k for k, v in pairs.items()}
        old_by, new_by = {a.order: a for a in self.old}, {a.order: a for a in self.new}

        # Di chuyển Điều: cặp không nằm trong dãy tăng dài nhất (theo thứ tự bản mới)
        seq = sorted(pairs.items(), key=lambda kv: kv[1])
        olds_seq = [o for o, _ in seq]
        lis = self._lis(olds_seq)
        moved = {o for o in olds_seq if o not in lis}

        art_map = {}
        for o, n in pairs.items():
            oa, na = old_by[o], new_by[n]
            if oa.number is not None and na.number is not None:
                art_map[oa.number] = na.number
        self.art_map = art_map

        renum = [(old_by[o], new_by[n]) for o, n in seq
                 if old_by[o].number is not None and old_by[o].number != new_by[n].number and o not in moved]
        renum_id = None
        if renum:
            desc = "; ".join(f"Điều {a.number} → Điều {b.number}" for a, b in renum)
            renum_id = self.new_change(vi_tri="Toàn hợp đồng", loai="Đánh lại số Điều",
                                       ban_cu=", ".join(f"Điều {a.number}. {a.title}" for a, _ in renum),
                                       ban_moi=", ".join(f"Điều {b.number}. {b.title}" for _, b in renum),
                                       chi_tiet=desc)

        # Điều bị xoá: chèn vào sau Điều cũ đứng trước nó đã được ghép cặp
        deleted_after = {}
        prev = None
        for a in self.old:
            if a.order in pairs:
                prev = a.order
            else:
                deleted_after.setdefault(prev, []).append(a)

        self.pending_moves = []  # (change_index, kind, para, art_label)
        for a in deleted_after.get(None, []):
            self._emit_deleted_article(a)
        for n in self.new:
            if n.order in inv:
                o = old_by[inv[n.order]]
                self._compare_pair(o, n, moved=o.order in moved, renum_id=renum_id)
                for d in deleted_after.get(o.order, []):
                    self._emit_deleted_article(d)
            else:
                self._emit_added_article(n)
        self._detect_paragraph_moves()
        return self.changes

    @staticmethod
    def _lis(seq):
        if not seq:
            return set()
        n = len(seq)
        best, prev = [1] * n, [-1] * n
        for i in range(n):
            for j in range(i):
                if seq[j] < seq[i] and best[j] + 1 > best[i]:
                    best[i], prev[i] = best[j] + 1, j
        i = max(range(n), key=lambda k: best[k])
        out = set()
        while i >= 0:
            out.add(seq[i])
            i = prev[i]
        return out

    def _cell(self, text):
        return text if len(text) <= self.max_cell else text[: self.max_cell - 1].rstrip() + "…"

    def _emit_deleted_article(self, a):
        body = " ".join(p.text for p in a.paras)
        cid = self.new_change(vi_tri=f"{a.label} (bản cũ)", loai="Xoá Điều",
                              ban_cu=f"{a.full_label()}: {body}", ban_moi="",
                              chi_tiet=f"Xoá toàn bộ {a.full_label()} ({len(a.paras)} đoạn)")
        self.merged.append({"segments": [(a.full_label(), "del")], "heading": True, "ids": [cid]})
        for p in a.paras:
            self.merged.append({"segments": [(p.text, "del")], "heading": False, "ids": [cid]})

    def _emit_added_article(self, a):
        body = " ".join(p.text for p in a.paras)
        cid = self.new_change(vi_tri=f"{a.label} (bản mới)", loai="Thêm Điều",
                              ban_cu="", ban_moi=f"{a.full_label()}: {body}",
                              chi_tiet=f"Thêm mới {a.full_label()} ({len(a.paras)} đoạn)")
        self.merged.append({"segments": [(a.full_label(), "ins")], "heading": True, "ids": [cid]})
        for p in a.paras:
            self.merged.append({"segments": [(p.text, "ins")], "heading": False, "ids": [cid]})

    def _pos(self, oa, na, op=None, np_=None):
        def lab(a, p):
            s = a.label
            if p is not None:
                s += f", khoản {p.num}" if p.num else f", đoạn {p.idx + 1}"
            return s
        lo = lab(oa, op) if oa is not None else None
        ln = lab(na, np_) if na is not None else None
        if lo and ln:
            if lo == ln:
                return ln
            return f"Cũ: {lo} / Mới: {ln}"
        return f"{lo} (bản cũ)" if lo else f"{ln} (bản mới)"

    def _compare_pair(self, oa, na, moved, renum_id):
        head_ids = []
        if moved:
            cid = self.new_change(vi_tri=f"Cũ: {oa.label} / Mới: {na.label}", loai="Di chuyển Điều",
                                  ban_cu=oa.full_label(), ban_moi=na.full_label(),
                                  chi_tiet=f"{oa.full_label()} được chuyển vị trí, nay đứng sau "
                                           f"{self.new[na.order - 1].full_label()} (số Điều mới: {na.number})")
            head_ids.append(cid)
        elif renum_id and oa.number != na.number:
            head_ids.append(renum_id)
        if oa.number is not None and norm(oa.title, True) != norm(na.title, True):
            cid = self.new_change(vi_tri=self._pos(oa, na), loai="Đổi tiêu đề Điều",
                                  ban_cu=oa.title, ban_moi=na.title, chi_tiet=word_diff(oa.title, na.title))
            head_ids.append(cid)
        if oa.number is not None:
            if oa.title != na.title or oa.number != na.number:
                segs = [(f"Điều {oa.number}. {oa.title}", "del"), (f"Điều {na.number}. {na.title}", "ins")] \
                    if (norm(oa.title, True) != norm(na.title, True) or moved or oa.number != na.number) \
                    else [(na.full_label(), None)]
            else:
                segs = [(na.full_label(), None)]
            self.merged.append({"segments": segs, "heading": True, "ids": head_ids})

        okeys = [norm(apply_ref_map(p.body, self.art_map), self.ic) for p in oa.paras]
        nkeys = [norm(p.body, self.ic) for p in na.paras]
        sm = SequenceMatcher(None, okeys, nkeys, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                for k in range(j2 - j1):
                    op_, np_ = oa.paras[i1 + k], na.paras[j1 + k]
                    if op_.text == np_.text or norm(op_.text, self.ic) == norm(np_.text, self.ic):
                        self.merged.append({"segments": [(np_.text, None)], "heading": False, "ids": []})
                    else:  # chỉ khác số thứ tự khoản (do đánh lại số) hoặc tham chiếu đã quy đổi
                        self.merged.append({"segments": word_ops(op_.text, np_.text), "heading": False,
                                            "ids": [renum_id] if renum_id else []})
                continue
            olist, nlist = list(range(i1, i2)), list(range(j1, j2))
            matched = self._pair_paras(oa, na, olist, nlist, okeys, nkeys)
            # duyệt theo thứ tự bản mới, chèn đoạn bị xoá vào đúng chỗ
            used_o = {o for o, _ in matched}
            m_by_n = {n: o for o, n in matched}
            pending_del = [o for o in olist if o not in used_o]
            for n in nlist:
                if n in m_by_n:
                    o = m_by_n[n]
                    while pending_del and pending_del[0] < o:
                        self._emit_deleted_para(oa, na, oa.paras[pending_del.pop(0)])
                    self._emit_modified_para(oa, na, oa.paras[o], na.paras[n])
                else:
                    self._emit_added_para(oa, na, na.paras[n])
            for o in pending_del:
                self._emit_deleted_para(oa, na, oa.paras[o])

    def _pair_paras(self, oa, na, olist, nlist, okeys, nkeys):
        cand = []
        for o in olist:
            for n in nlist:
                r = ratio(okeys[o], nkeys[n])
                po, pn = oa.paras[o].num, na.paras[n].num
                same_num = bool(po and pn and apply_ref_map("khoản " + po, self.art_map) == "khoản " + pn)
                if r >= 0.5 or (same_num and r >= 0.3):
                    cand.append((r, o, n))
        res, uo, un = [], set(), set()
        for r, o, n in sorted(cand, reverse=True):
            if o in uo or n in un:
                continue
            if any((o < o2) != (n < n2) for o2, n2 in res):
                continue  # giữ thứ tự
            res.append((o, n))
            uo.add(o)
            un.add(n)
        return res

    def _emit_added_para(self, oa, na, p):
        cid = self.new_change(vi_tri=self._pos(None, na, None, p), loai="Thêm khoản/đoạn",
                              ban_cu="", ban_moi=p.text, chi_tiet="Đoạn mới hoàn toàn")
        self.pending_moves.append((cid, "ins", p, na))
        self.merged.append({"segments": [(p.text, "ins")], "heading": False, "ids": [cid]})

    def _emit_deleted_para(self, oa, na, p):
        cid = self.new_change(vi_tri=self._pos(oa, None, p, None), loai="Xoá khoản/đoạn",
                              ban_cu=p.text, ban_moi="", chi_tiet="Đoạn bị xoá toàn bộ")
        self.pending_moves.append((cid, "del", p, oa))
        self.merged.append({"segments": [(p.text, "del")], "heading": False, "ids": [cid]})

    def _emit_modified_para(self, oa, na, op_, np_):

        sa, sb = split_sentences(op_.body), split_sentences(np_.body)
        ka = [norm(apply_ref_map(s, self.art_map), self.ic) for s in sa]
        kb = [norm(s, self.ic) for s in sb]
        ids = []
        for op, i1, i2, j1, j2 in SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            old_s, new_s = " ".join(sa[i1:i2]), " ".join(sb[j1:j2])
            if norm(apply_ref_map(old_s, self.art_map), self.ic) == norm(new_s, self.ic):
                continue
            loai = "Thêm câu" if not old_s else "Xoá câu" if not new_s else "Sửa câu chữ"
            mapped = apply_ref_map(old_s, self.art_map)
            if old_s and new_s:
                detail = word_diff(mapped, new_s)
                if norm(REF_RE.sub("#", mapped), self.ic) == norm(REF_RE.sub("#", new_s), self.ic):
                    loai = "Đổi tham chiếu điều khoản"
                    detail += (" | Lưu ý: phần [-...-] là số Điều/khoản mà tham chiếu cũ lẽ ra phải mang sau khi đánh lại số; "
                               "bản mới lại ghi số ở phần {+...+}. Kiểm tra đối tác cố ý đổi hay quên cập nhật tham chiếu.")
            else:
                detail = ("Câu bị xoá: " + old_s) if old_s else ("Câu thêm mới: " + new_s)
            shown_old = old_s if loai != "Đổi tham chiếu điều khoản" else f"{old_s} (quy đổi theo số mới: {mapped})"
            cid = self.new_change(vi_tri=self._pos(oa, na, op_, np_), loai=loai, ban_cu=shown_old, ban_moi=new_s,
                                  chi_tiet=detail, so_sanh_cu=mapped)
            ids.append(cid)

        segs = word_ops(op_.text, np_.text)
        self.merged.append({"segments": segs, "heading": False, "ids": ids})

    def _detect_paragraph_moves(self):
        dels = [(cid, p, a) for cid, k, p, a in self.pending_moves if k == "del"]
        ins = [(cid, p, a) for cid, k, p, a in self.pending_moves if k == "ins"]
        used = set()
        for dcid, dp, da in dels:
            best = None
            for icid, ip, ia in ins:
                if icid in used:
                    continue
                r = ratio(norm(apply_ref_map(dp.body, self.art_map), self.ic), norm(ip.body, self.ic))
                if r >= 0.7 and (best is None or r > best[0]):
                    best = (r, icid, ip, ia)
            if not best:
                continue
            r, icid, ip, ia = best
            used.add(icid)
            dch = next(c for c in self.changes if c["id"] == dcid)
            ich = next(c for c in self.changes if c["id"] == icid)
            identical = norm(apply_ref_map(dp.body, self.art_map), self.ic) == norm(ip.body, self.ic)
            dch.update({"loai": "Di chuyển khoản" if identical else "Di chuyển khoản; Sửa câu chữ",
                        "vi_tri": f"Cũ: {self._pos(da, None, dp, None).replace(' (bản cũ)', '')} / "
                                  f"Mới: {self._pos(None, ia, None, ip).replace(' (bản mới)', '')}",
                        "ban_moi": ip.text,
                        "chi_tiet": "Chuyển nguyên văn" if identical else word_diff(dp.body, ip.body),
                        "so_lieu": number_changes(dp.text, ip.text),
                        "tu_khoa": keyword_changes(dp.text, ip.text)})
            ich["_gop_vao"] = dcid
            for m in self.merged:
                if icid in m["ids"]:
                    m["ids"] = [dcid if x == icid else x for x in m["ids"]]
        if used:
            self.changes = [c for c in self.changes if "_gop_vao" not in c]
            remap = {}
            for i, c in enumerate(self.changes, 1):
                remap[c["id"]] = f"TĐ-{i:02d}"
                c["id"] = remap[c["id"]]
            for m in self.merged:
                m["ids"] = [remap.get(x, x) for x in m["ids"]]


# ---------------------------------------------------------------- xuất kết quả
def md_escape(s):
    return s.replace("|", "\\|").replace("\n", " ")


def to_markdown(result, max_cell):
    def cell(t):
        t = md_escape(t) if t else "(không có)"
        return t if len(t) <= max_cell else t[: max_cell - 1].rstrip() + "…"
    out = [f"# Bảng khung so sánh: {result['ban_cu']} → {result['ban_moi']}", "",
           f"Tổng số thay đổi phát hiện: {len(result['thay_doi'])}", ""]
    st = result["thong_ke"]
    out.append("Thống kê theo loại: " + "; ".join(f"{k}: {v}" for k, v in st.items()) if st else "Không có thay đổi.")
    out += ["", "| # | Vị trí | Bản cũ | Bản mới | Loại thay đổi | Ảnh hưởng tới bên mình | Mức độ | Đề xuất |",
            "|---|---|---|---|---|---|---|---|"]
    for c in result["thay_doi"]:
        out.append(f"| {c['id']} | {md_escape(c['vi_tri'])} | {cell(c['ban_cu'])} | {cell(c['ban_moi'])} | "
                   f"{md_escape(c['loai'])} | {{phân_tích}} | {{mức_độ}} | {{đề_xuất}} |")
    out += ["", "## Chi tiết từng thay đổi (do script trích)", ""]
    for c in result["thay_doi"]:
        out.append(f"- **{c['id']}** ({c['loai']}) {c['vi_tri']}: {c['chi_tiet'] or 'xem cột Bản cũ / Bản mới'}")
        for s in c["so_lieu"]:
            out.append(f"  - {s['loai']}: {', '.join(s['cu']) or '(không có)'} → {', '.join(s['moi']) or '(không có)'}")
        if c["tu_khoa"]:
            out.append(f"  - Từ khoá nhạy cảm thay đổi: {'; '.join(c['tu_khoa'])}")
    if result["doi_so_dieu"]:
        out += ["", "## Bảng đối chiếu số Điều (cũ → mới)", ""]
        out.append(", ".join(f"{k} → {v}" for k, v in result["doi_so_dieu"].items()))
    return "\n".join(out) + "\n"


def compare_files(old_path, new_path, ignore_case=False, max_cell=300):
    old_arts, new_arts = parse(read_lines(Path(old_path))), parse(read_lines(Path(new_path)))
    cmp_ = Comparer(old_arts, new_arts, ignore_case, max_cell)
    changes = cmp_.run()
    stats = {}
    for c in changes:
        k = c["loai"].split(";")[0]
        stats[k] = stats.get(k, 0) + 1
    result = {
        "ban_cu": Path(old_path).name, "ban_moi": Path(new_path).name,
        "so_dieu_cu": sum(1 for a in old_arts if a.number is not None),
        "so_dieu_moi": sum(1 for a in new_arts if a.number is not None),
        "doi_so_dieu": {f"Điều {k}": f"Điều {v}" for k, v in sorted(cmp_.art_map.items()) if k != v},
        "thong_ke": stats, "thay_doi": changes,
    }
    return result, cmp_.merged


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ban_cu", help="File phiên bản cũ (.docx/.txt/.md)")
    ap.add_argument("ban_moi", help="File phiên bản mới (.docx/.txt/.md)")
    ap.add_argument("-j", "--json", help="Ghi danh sách thay đổi ra file JSON")
    ap.add_argument("-o", "--output", help="Ghi bảng khung markdown (3 cột phân tích để trống)")
    ap.add_argument("--ignore-case", action="store_true", help="Bỏ qua khác biệt chữ hoa/thường")
    ap.add_argument("--max-cell", type=int, default=300, help="Số ký tự tối đa mỗi ô Bản cũ/Bản mới (mặc định 300)")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    for p in (args.ban_cu, args.ban_moi):
        if not Path(p).exists():
            print(f"LỖI: không tìm thấy file {p}")
            sys.exit(1)
    result, _ = compare_files(args.ban_cu, args.ban_moi, args.ignore_case, args.max_cell)
    if args.json:
        Path(args.json).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    md = to_markdown(result, args.max_cell)
    if args.output:
        Path(args.output).write_text(md, encoding="utf-8")
    print(f"Bản cũ: {result['ban_cu']} ({result['so_dieu_cu']} Điều) | Bản mới: {result['ban_moi']} ({result['so_dieu_moi']} Điều)")
    print(f"Tổng số thay đổi: {len(result['thay_doi'])}")
    for k, v in result["thong_ke"].items():
        print(f"  - {k}: {v}")
    if result["doi_so_dieu"]:
        print("Đánh lại số Điều: " + ", ".join(f"{k}→{v}" for k, v in result["doi_so_dieu"].items()))
    print()
    for c in result["thay_doi"]:
        nums = "; ".join(f"{s['loai']}: {', '.join(s['cu']) or '-'} → {', '.join(s['moi']) or '-'}" for s in c["so_lieu"])
        print(f"{c['id']} | {c['vi_tri']} | {c['loai']}" + (f" | {nums}" if nums else ""))
        if c["chi_tiet"]:
            print(f"       {c['chi_tiet'][:300]}")
    if args.json:
        print(f"\nĐã ghi JSON: {args.json}")
    if args.output:
        print(f"Đã ghi bảng khung: {args.output}")


if __name__ == "__main__":
    main()
