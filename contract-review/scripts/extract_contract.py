#!/usr/bin/env python3
"""Trích xuất cấu trúc và kiểm tra nhất quán nội bộ một hợp đồng (.docx, .txt, .md).

Script KHÔNG đánh giá điều khoản có lợi hay bất lợi; nó chỉ làm phần máy làm tốt hơn người:
1. Cấu trúc: danh sách Điều, các khoản (x.y), phụ lục; số Điều bị trùng / nhảy cóc.
2. Số tiền: liệt kê mọi số tiền; số tiền có "(Bằng chữ: ...)" thì đọc phần chữ và so với phần số;
   dòng "Tổng cộng" trong bảng phải bằng tổng các dòng phía trên.
3. Ngày tháng: dạng dd/mm/yyyy và "ngày ... tháng ... năm ..." phải là ngày có thật.
4. Tỷ lệ phạt: dòng có chữ "phạt" và tỷ lệ % lớn hơn ngưỡng --max-penalty (mặc định 8).
5. Tham chiếu: "Điều x", "khoản y Điều x", "Điều x.y", "Phụ lục x" phải tồn tại trong hợp đồng
   (bỏ qua tham chiếu tới văn bản luật như "Điều 301 Luật Thương mại").
6. Tên các bên: tên công ty viết gần giống nhưng khác nhau; cách gọi "Bên X" dùng mà chưa định nghĩa.
7. Điểm nóng: các dòng chứa từ khoá rủi ro (tự động gia hạn, đơn phương, khấu trừ, gián tiếp...)
   để người rà soát đọc kỹ.

Mức báo:
- LỖI: sai chắc chắn (số tiền chữ khác số, ngày không tồn tại, tham chiếu Điều/khoản không có,
  số Điều trùng hoặc nhảy cóc).
- CẢNH BÁO: cần người xem (tên bên viết khác nhau, tỷ lệ phạt vượt ngưỡng, phụ lục được nhắc
  nhưng không có trong file, cách gọi bên chưa định nghĩa).

Cách dùng:
    python extract_contract.py hop_dong.docx
    python extract_contract.py hop_dong.md -o ket_qua.md --json ket_qua.json --text hop_dong.txt
    python extract_contract.py hop_dong.txt --max-penalty 8 --strict

Mã thoát: 0 = không có LỖI; 1 = có LỖI (với --strict: có LỖI hoặc CẢNH BÁO).
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

# ---------------------------------------------------------------- đọc file

def read_contract(path):
    p = Path(path)
    if p.suffix.lower() == ".docx":
        try:
            from docx import Document
        except ImportError:
            sys.exit("Cần cài python-docx để đọc .docx: pip install python-docx")
        doc = Document(str(p))
        lines = []
        body = doc.element.body
        for child in body.iterchildren():
            tag = child.tag.rsplit("}", 1)[-1]
            if tag == "p":
                text = "".join(t.text or "" for t in child.iter() if t.tag.endswith("}t"))
                lines.append(text)
            elif tag == "tbl":
                for tr in child.iter():
                    if not tr.tag.endswith("}tr"):
                        continue
                    cells = []
                    for tc in tr:
                        if tc.tag.endswith("}tc"):
                            cells.append(" ".join(
                                "".join(t.text or "" for t in para.iter() if t.tag.endswith("}t"))
                                for para in tc if para.tag.endswith("}p")).strip())
                    lines.append("| " + " | ".join(cells) + " |")
        text = "\n".join(lines)
    else:
        text = p.read_text(encoding="utf-8-sig")
    return unicodedata.normalize("NFC", text)


def plain(line):
    """Bỏ ký hiệu markdown để nhận diện tiêu đề."""
    return re.sub(r"^[#>\s]*|\*\*|__", "", line).strip()

# ---------------------------------------------------------------- cấu trúc

ART_RE = re.compile(r"^(?:Điều|ĐIỀU|Article|ARTICLE)\s+(\d+)\s*[.:\-–]?\s*(.*)$")
SUB_RE = re.compile(r"^(\d+)\.(\d+)(?:\.(\d+))?\.?\s")
KHOAN_RE = re.compile(r"^(\d+)[.)]\s+\S")
APPX_RE = re.compile(r"^(?:PHỤ LỤC|Phụ lục|PHU LUC|APPENDIX|Appendix|Annex|ANNEX)\s*(?:số\s*)?([0-9IVX]+)", re.I)


def parse_structure(lines):
    articles = []          # [{so, tieu_de, dong, khoan:set}]
    appendices = set()
    cur = None
    for i, raw in enumerate(lines, 1):
        s = plain(raw)
        if not s:
            continue
        m = ART_RE.match(s)
        if m:
            cur = {"so": int(m.group(1)), "tieu_de": m.group(2).strip(), "dong": i, "khoan": set()}
            articles.append(cur)
            continue
        m = APPX_RE.match(s)
        if m and (raw.lstrip().startswith("#") or s.isupper() or len(s) < 80):
            appendices.add(m.group(1).lstrip("0").upper() or "0")
            cur = None
            continue
        if cur is None:
            continue
        m = SUB_RE.match(s)
        if m and int(m.group(1)) == cur["so"]:
            cur["khoan"].add(int(m.group(2)))
            continue
        m = KHOAN_RE.match(s)
        if m:
            cur["khoan"].add(int(m.group(1)))
    return articles, appendices


def structure_issues(articles):
    errors = []
    nums = [a["so"] for a in articles]
    seen = set()
    for a in articles:
        if a["so"] in seen:
            errors.append(f"Số Điều bị trùng: Điều {a['so']} (dòng {a['dong']}).")
        seen.add(a["so"])
    uniq = sorted(set(nums))
    if uniq:
        missing = [n for n in range(uniq[0], uniq[-1] + 1) if n not in seen]
        if missing:
            errors.append("Số Điều nhảy cóc, thiếu: " + ", ".join(f"Điều {n}" for n in missing) + ".")
    return errors

# ---------------------------------------------------------------- số bằng chữ

DIGITS = {"không": 0, "một": 1, "mốt": 1, "hai": 2, "ba": 3, "bốn": 4, "tư": 4, "năm": 5,
          "lăm": 5, "nhăm": 5, "sáu": 6, "bảy": 7, "bẩy": 7, "tám": 8, "chín": 9}
BIG = {"nghìn": 1000, "ngàn": 1000, "triệu": 10**6, "tỷ": 10**9, "tỉ": 10**9}
STOP = {"đồng", "đ", "vnđ", "vnd", "usd", "đô", "dollar", "euro", "eur", "phẩy"}


def words_to_number(text):
    """Đọc số tiền viết bằng chữ tiếng Việt. Trả None nếu không đọc được."""
    words = re.findall(r"[^\W\d_]+", text.lower())
    result, current, pending, seen = 0, 0, 0, False
    for w in words:
        if w in STOP:
            break
        if w in DIGITS:
            d = DIGITS[w]
            current += d
            pending = d
            seen = True
        elif w == "mười":
            current += 10
            pending = 0
            seen = True
        elif w == "mươi":
            current += pending * 9
            pending = 0
        elif w == "trăm":
            current += pending * 99 if pending else 0
            pending = 0
        elif w in BIG:
            if BIG[w] == 10**9:
                result = (result + current) * 10**9
            else:
                result += current * BIG[w]
            current, pending = 0, 0
        # linh, lẻ, chẵn, và, ... bỏ qua
    return result + current if seen else None


AMOUNT_RE = re.compile(
    r"(\d{1,3}(?:[.,]\d{3})+|\d+)\s*(đồng|VNĐ|VND|đ\b|USD|EUR)", re.I)
WORDS_RE = re.compile(r"\(\s*[Bb]ằng chữ\s*:\s*([^)]+)\)")


def to_int(num):
    return int(re.sub(r"[.,]", "", num))


def check_amounts(lines):
    amounts, errors = [], []
    for i, line in enumerate(lines, 1):
        for m in AMOUNT_RE.finditer(line):
            value = to_int(m.group(1))
            item = {"dong": i, "so_tien": m.group(1), "don_vi": m.group(2), "gia_tri": value}
            w = WORDS_RE.search(line, m.end(), min(len(line), m.end() + 80))
            if w:
                parsed = words_to_number(w.group(1))
                item["bang_chu"] = w.group(1).strip()
                item["gia_tri_bang_chu"] = parsed
                if parsed is None:
                    errors.append(f"Dòng {i}: không đọc được phần bằng chữ \"{w.group(1).strip()}\".")
                elif parsed != value:
                    errors.append(
                        f"Dòng {i}: số tiền bằng số {m.group(1)} {m.group(2)} khác bằng chữ "
                        f"\"{w.group(1).strip()}\" (= {parsed:,}".replace(",", ".") + ").")
            amounts.append(item)
    return amounts, errors

def num_cell(c):
    c = re.sub(r"[*\s]|đồng|VNĐ|VND", "", c)
    return to_int(c) if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+|\d+", c) else None


def check_table_totals(lines):
    """Dòng 'Tổng' / 'Cộng' trong bảng phải bằng tổng các dòng phía trên (cùng cột)."""
    errors, table = [], []
    for i, line in enumerate(lines + [""], 1):
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            if any(re.search(r"(?:Tổng|TỔNG|Cộng|CỘNG)", c) for c in cells):
                for col, c in enumerate(cells):
                    v = num_cell(c)
                    if v is None:
                        continue
                    vals = [num_cell(r[col]) for r in table if col < len(r)]
                    vals = [x for x in vals if x is not None]
                    if len(vals) >= 2 and sum(vals) != v:
                        errors.append(f"Dòng {i}: ô tổng {c.strip('* ')} khác tổng các dòng phía trên ("
                                      + f"{sum(vals):,}".replace(",", ".") + ").")
                table = []
            else:
                table.append(cells)
        else:
            table = []
    return errors

# ---------------------------------------------------------------- ngày

DATE_RE = re.compile(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b")
DATE_WORD_RE = re.compile(r"ngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})\s+năm\s+(\d{4})", re.I)


def check_dates(lines):
    dates, errors = [], []
    for i, line in enumerate(lines, 1):
        for rx in (DATE_RE, DATE_WORD_RE):
            for m in rx.finditer(line):
                d, mth, y = (int(x) for x in m.groups())
                try:
                    date(y, mth, d)
                    dates.append({"dong": i, "ngay": f"{d:02d}/{mth:02d}/{y}"})
                except ValueError:
                    errors.append(f"Dòng {i}: ngày không tồn tại \"{m.group(0)}\".")
    return dates, errors

# ---------------------------------------------------------------- tỷ lệ phạt

PCT_RE = re.compile(r"(\d+(?:[.,]\d+)?)\s*%")


def check_percent(lines, max_penalty):
    items, warnings = [], []
    for i, line in enumerate(lines, 1):
        for m in PCT_RE.finditer(line):
            v = float(m.group(1).replace(",", "."))
            items.append({"dong": i, "ty_le": v})
            if "phạt" in line.lower() and v > max_penalty:
                warnings.append(
                    f"Dòng {i}: tỷ lệ phạt {m.group(0)} vượt ngưỡng {max_penalty:g}% "
                    "(Luật Thương mại 2005 Điều 301 giới hạn 8% phần nghĩa vụ bị vi phạm với hợp đồng thương mại; "
                    "đối chiếu văn bản hiện hành, pháp chế duyệt).")
    return items, warnings

# ---------------------------------------------------------------- tham chiếu

LAW_AFTER = re.compile(r"^[^.;\n]{0,25}?(Luật|Bộ luật|BLDS|LTM|Nghị định|Thông tư|Quyết định|Công ước|Incoterms|Pháp lệnh|Hiến pháp|Law|Code|Decree)", re.I)
REF_KHOAN_RE = re.compile(r"[Kk]hoản\s+(\d+)(?:\s*,\s*(?:và\s+)?\d+)*\s+(?:của\s+)?Điều\s+(\d+)")
REF_DOT_RE = re.compile(r"(?:Điều|[Mm]ục|[Kk]hoản)\s+(\d+)\.(\d+)")
REF_ART_RE = re.compile(r"(?:Điều|Article)\s+(\d+)(?!\d)(?!\.\d)")
REF_APPX_RE = re.compile(r"(?:Phụ lục|PHỤ LỤC|Appendix|Annex)\s*(?:số\s*)?([0-9IVX]+)\b")


def check_refs(lines, articles, appendices):
    errors, warnings = [], []
    art = {a["so"]: a for a in articles}
    heading_lines = {a["dong"] for a in articles}
    reported = set()
    for i, line in enumerate(lines, 1):
        if i in heading_lines:
            continue
        for m in REF_KHOAN_RE.finditer(line):
            if LAW_AFTER.match(line[m.end():]):
                continue
            k, a = int(m.group(1)), int(m.group(2))
            if a not in art:
                reported.add((i, a))
                errors.append(f"Dòng {i}: tham chiếu \"{m.group(0)}\" nhưng hợp đồng không có Điều {a}.")
            elif art[a]["khoan"] and k not in art[a]["khoan"]:
                errors.append(f"Dòng {i}: tham chiếu \"{m.group(0)}\" nhưng Điều {a} chỉ có khoản "
                              + ", ".join(str(x) for x in sorted(art[a]["khoan"])) + ".")
        for m in REF_DOT_RE.finditer(line):
            if LAW_AFTER.match(line[m.end():]):
                continue
            a, k = int(m.group(1)), int(m.group(2))
            if a not in art:
                reported.add((i, a))
                errors.append(f"Dòng {i}: tham chiếu \"{m.group(0)}\" nhưng hợp đồng không có Điều {a}.")
            elif art[a]["khoan"] and k not in art[a]["khoan"]:
                errors.append(f"Dòng {i}: tham chiếu \"{m.group(0)}\" nhưng Điều {a} không có khoản {a}.{k}.")
        for m in REF_ART_RE.finditer(line):
            if LAW_AFTER.match(line[m.end():]):
                continue
            a = int(m.group(1))
            if a not in art and (i, a) not in reported:
                errors.append(f"Dòng {i}: tham chiếu \"Điều {a}\" nhưng hợp đồng không có Điều {a}.")
        for m in REF_APPX_RE.finditer(line):
            key = m.group(1).lstrip("0").upper() or "0"
            if key not in appendices:
                w = f"Phụ lục {m.group(1)} được nhắc (dòng {i}) nhưng không có trong file - hỏi đối tác gửi kèm."
                if w.split(" (")[0] not in " ".join(warnings):
                    warnings.append(w)
    return errors, warnings

# ---------------------------------------------------------------- các bên

COMPANY_RE = re.compile(
    r"((?:CÔNG TY|Công ty|công ty)\s+(?:CỔ PHẦN|Cổ phần|cổ phần|TNHH|Trách nhiệm hữu hạn|TRÁCH NHIỆM HỮU HẠN|"
    r"HỢP DANH|Hợp danh)[^\n,;()“\"|:*]{3,90}?)(?=\s*(?:[,;()“\"|:*\n]|$|\s-\s|\s–\s|\s(?:có|sau đây|với|và|là|theo|tại|đã|cam kết|chịu|được|bảo đảm|phải)\s))")
ALIAS_USE_RE = re.compile(r"\bBên\s+(A|B|C|D|Mua|Bán|Thuê|Cho thuê|Cung cấp|Sử dụng|Giao|Nhận)\b")
ALIAS_DEF_RE = re.compile(r"(?:gọi (?:tắt )?là\s*[“\"']?\s*Bên\s+(\w+(?: thuê)?)|^\s*[#*\s]*BÊN\s+(A|B|C|D|MUA|BÁN|THUÊ|CHO THUÊ|CUNG CẤP|SỬ DỤNG)\b)", re.M)


def norm_name(n):
    n = unicodedata.normalize("NFC", n).upper()
    n = n.replace("TRÁCH NHIỆM HỮU HẠN", "TNHH")
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", n)).strip()


def check_parties(text):
    warnings = []
    names = {}
    for m in COMPANY_RE.finditer(text):
        raw = re.sub(r"\s+", " ", m.group(1)).strip(" .")
        names.setdefault(norm_name(raw), raw)
    keys = list(names)
    reported = set()
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            if a == b or (a, b) in reported:
                continue
            ratio = difflib.SequenceMatcher(None, a, b).ratio()
            if ratio >= 0.8:
                reported.add((a, b))
                warnings.append(f"Tên bên viết khác nhau: \"{names[a]}\" và \"{names[b]}\" - xác nhận tên đúng theo Giấy chứng nhận đăng ký doanh nghiệp.")
    defined = set()
    for m in ALIAS_DEF_RE.finditer(text):
        defined.add((m.group(1) or m.group(2)).capitalize())
    used = {m.group(1).capitalize() for m in ALIAS_USE_RE.finditer(text)}
    for u in sorted(used - defined):
        warnings.append(f"Cách gọi \"Bên {u}\" được dùng nhưng không thấy định nghĩa (\"sau đây gọi là Bên {u}\" hoặc tiêu đề BÊN {u.upper()}).")
    return sorted(set(names.values())), warnings

# ---------------------------------------------------------------- điểm nóng

HOT = ["tự động gia hạn", "tự động được gia hạn", "đơn phương", "phạt", "bồi thường", "toàn bộ thiệt hại",
       "gián tiếp", "khấu trừ", "bù trừ", "không hoàn lại", "theo đánh giá của", "toàn quyền", "độc quyền",
       "bất kỳ", "không giới hạn", "không cần", "được coi là", "chỉ được", "miễn trừ", "không chịu trách nhiệm", "từ chối", "tạm ngừng",
       "điều chỉnh giá", "thông báo trước", "lãi chậm", "bảo lãnh", "đặt cọc", "chuyển nhượng",
       "thuộc sở hữu", "bảo mật", "không cạnh tranh", "trọng tài", "tòa án", "toà án", "luật áp dụng"]


def hotspots(lines, articles):
    starts = sorted((a["dong"], a["so"]) for a in articles)
    out = []
    for i, line in enumerate(lines, 1):
        low = line.lower()
        found = [k for k in HOT if k in low]
        if not found:
            continue
        art = None
        for d, so in starts:
            if d <= i:
                art = so
        snippet = plain(line)
        out.append({"dong": i, "dieu": art, "tu_khoa": found,
                    "trich": snippet[:180] + ("..." if len(snippet) > 180 else "")})
    return out

# ---------------------------------------------------------------- xuất

def to_markdown(res):
    L = [f"# Kết quả trích xuất: {res['file']}", ""]
    L += ["## Cấu trúc", "", "| Điều | Tiêu đề | Dòng | Khoản |", "|---|---|---|---|"]
    for a in res["dieu"]:
        L.append(f"| {a['so']} | {a['tieu_de'] or '-'} | {a['dong']} | {', '.join(map(str, a['khoan'])) or '-'} |")
    L += ["", "Phụ lục có trong file: " + (", ".join(res["phu_luc"]) or "Không có"), ""]
    L += ["## Lỗi nhất quán", ""] + ([f"- {e}" for e in res["loi"]] or ["- Không có"])
    L += ["", "## Cảnh báo", ""] + ([f"- {w}" for w in res["canh_bao"]] or ["- Không có"])
    L += ["", "## Tên các bên tìm thấy", ""] + ([f"- {n}" for n in res["ten_cac_ben"]] or ["- Không có"])
    L += ["", "## Số tiền", "", "| Dòng | Số tiền | Bằng chữ |", "|---|---|---|"]
    for a in res["so_tien"]:
        L.append(f"| {a['dong']} | {a['so_tien']} {a['don_vi']} | {a.get('bang_chu', '-')} |")
    L += ["", "## Ngày tháng", ""] + [f"- Dòng {d['dong']}: {d['ngay']}" for d in res["ngay"]]
    L += ["", "## Điểm nóng cần đọc kỹ", "", "| Dòng | Điều | Từ khoá | Trích |", "|---|---|---|---|"]
    for h in res["diem_nong"]:
        trich = h["trich"].replace("|", "/")
        L.append(f"| {h['dong']} | {h['dieu'] or '-'} | {', '.join(h['tu_khoa'])} | {trich} |")
    return "\n".join(L) + "\n"


def analyze(path, max_penalty):
    text = read_contract(path)
    lines = text.splitlines()
    articles, appendices = parse_structure(lines)
    errors, warnings = [], []
    if not articles:
        warnings.append("Không nhận diện được Điều nào (tiêu đề dạng 'Điều 1.' / 'ARTICLE 1'). Kiểm tra định dạng file.")
    errors += structure_issues(articles)
    amounts, e = check_amounts(lines); errors += e
    errors += check_table_totals(lines)
    dates, e = check_dates(lines); errors += e
    pcts, w = check_percent(lines, max_penalty); warnings += w
    e, w = check_refs(lines, articles, appendices); errors += e; warnings += w
    names, w = check_parties(text); warnings += w
    return text, {
        "file": Path(path).name,
        "dieu": [{"so": a["so"], "tieu_de": a["tieu_de"], "dong": a["dong"], "khoan": sorted(a["khoan"])} for a in articles],
        "phu_luc": sorted(appendices),
        "loi": errors, "canh_bao": warnings, "ten_cac_ben": names,
        "so_tien": amounts, "ngay": dates, "ty_le": pcts,
        "diem_nong": hotspots(lines, articles),
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="Hợp đồng .docx / .txt / .md")
    ap.add_argument("-o", "--output", help="Ghi kết quả đầy đủ ra file .md")
    ap.add_argument("--json", help="Ghi kết quả ra file .json")
    ap.add_argument("--text", help="Ghi văn bản đã trích (có thể đọc lại) ra file .txt")
    ap.add_argument("--max-penalty", type=float, default=8.0, help="Ngưỡng %% phạt để cảnh báo (mặc định 8)")
    ap.add_argument("--strict", action="store_true", help="Có CẢNH BÁO cũng trả mã thoát 1")
    args = ap.parse_args()

    text, res = analyze(args.file, args.max_penalty)
    if args.text:
        Path(args.text).write_text(text, encoding="utf-8")
    if args.output:
        Path(args.output).write_text(to_markdown(res), encoding="utf-8")
    if args.json:
        Path(args.json).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Hợp đồng: {res['file']} - {len(res['dieu'])} Điều, phụ lục: {', '.join(res['phu_luc']) or 'không có'}")
    print(f"Số tiền: {len(res['so_tien'])} | Ngày: {len(res['ngay'])} | Tỷ lệ %: {len(res['ty_le'])} | Điểm nóng: {len(res['diem_nong'])} dòng")
    for e in res["loi"]:
        print("LỖI:", e)
    for w in res["canh_bao"]:
        print("CẢNH BÁO:", w)
    if res["loi"] or (args.strict and res["canh_bao"]):
        print(f"\nKết quả: CÓ VẤN ĐỀ NHẤT QUÁN ({len(res['loi'])} lỗi, {len(res['canh_bao'])} cảnh báo)")
        sys.exit(1)
    print(f"\nKết quả: ĐẠT ({len(res['canh_bao'])} cảnh báo cần xem)")


if __name__ == "__main__":
    main()
