#!/usr/bin/env python3
"""Ẩn danh hoá dữ liệu trước khi dán vào công cụ AI (chạy trên máy, không gửi dữ liệu đi đâu).

Nhận diện (ưu tiên dữ liệu Việt Nam): số điện thoại, email, CCCD, CMND, số tài khoản ngân hàng,
số thẻ (kiểm tra Luhn), mã số thuế, biển số xe, ngày sinh, địa chỉ (sau từ khoá), họ tên
(theo danh xưng hoặc họ phổ biến), mật khẩu/OTP/khoá API, và danh sách tên riêng do người dùng cung cấp.

Mỗi giá trị được thay bằng mã giả cố định, ví dụ [SDT_001], [TEN_002]; cùng một giá trị luôn ra cùng một mã.
Bảng đối chiếu (mã -> giá trị thật) lưu riêng để khôi phục bằng restore.py. KHÔNG dán bảng này vào AI.

Hỗ trợ: .txt, .md, .csv, .docx (cần python-docx, xuất ra .txt), .xlsx (cần openpyxl, xuất ra .csv theo từng sheet).
Với bảng (csv/xlsx): cột có tiêu đề như "Họ tên", "SĐT", "Email", "STK", "CCCD", "Địa chỉ"... được ẩn danh toàn bộ cột.

Cách dùng:
    python redact.py <file> --preview                    # xem thống kê, chưa ghi file
    python redact.py <file> [--terms ten_rieng.txt] [--map bang_doi_chieu.json] [-o thu_muc_ra]
    python redact.py <file_da_an_danh> --scan-only       # quét lại, mã thoát 1 nếu còn sót
"""
import argparse
import csv
import io
import json
import re
import sys
import unicodedata
from collections import Counter, OrderedDict
from datetime import date
from pathlib import Path

SURNAMES = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ",
            "Hồ", "Ngô", "Dương", "Lý", "Đinh", "Trương", "Lâm", "Mai", "Đào", "Tạ", "Hà", "Lương", "Cao",
            "Châu", "Tô", "Trịnh", "Đoàn", "Vương", "Kiều", "Quách", "Thái", "Từ", "Lục", "Triệu"]
# Lớp ký tự chữ hoa / chữ thường Latin (gồm tiếng Việt có dấu) dựng bằng str.isupper()/islower(),
# vì dải À-Ỹ trong Unicode xen kẽ chữ hoa và chữ thường nên không dùng dải ký tự được.
_LATIN = [chr(c) for r in ((0x41, 0x250), (0x1E00, 0x1F00)) for c in range(*r)]
UPPER = "".join(re.escape(c) for c in _LATIN if c.isalpha() and c.isupper())
LOWER = "".join(re.escape(c) for c in _LATIN if c.isalpha() and c.islower())
CAP_WORD = rf"[{UPPER}][{LOWER}]*"
TITLE_PREFIX = r"(?i:anh|chị|ông|bà|cô|chú|bác|em|KH|khách hàng|Mr\.?|Mrs\.?|Ms\.?|Miss)"
PREFIX_WORDS = {"anh", "chị", "chi", "ông", "ong", "bà", "ba", "cô", "co", "chú", "chu", "bác", "bac", "em",
                "mr", "mrs", "ms", "miss"}
BANK_KW = (r"(?:STK|số tài khoản|so tai khoan|tài khoản|tai khoan|\bTK\b|account|a/c|Vietcombank|VCB|Techcombank|TCB|"
           r"BIDV|Vietinbank|Agribank|MB ?Bank|\bMB\b|ACB|VPBank|TPBank|Sacombank|HDBank|SHB|VIB|OCB|SeABank|MSB|ngân hàng|ngan hang)")
ID_KW = r"(?:CCCD|căn cước|can cuoc|CMND|chứng minh|chung minh|số định danh|so dinh danh|ID|hộ chiếu|ho chieu|passport)"
TAX_KW = r"(?:MST|mã số thuế|ma so thue|tax code|TIN)"
DOB_KW = r"(?:ngày sinh|ngay sinh|sinh ngày|sinh ngay|năm sinh|nam sinh|DOB|date of birth)"
ADDR_KW = r"(?:địa chỉ|dia chi|đ/c|đc|address|thường trú|thuong tru|tạm trú|tam tru|nơi ở|noi o)"
SECRET_KW = r"(?:mật khẩu|mat khau|password|passwd|pass|pwd|OTP|mã PIN|ma PIN|PIN)"

# (loại, regex, nhóm chứa giá trị) - thứ tự = độ ưu tiên khi chồng lấn
PATTERNS = [
    ("BIMAT", re.compile(rf"{SECRET_KW}\s*[:=]\s*(\S+)", re.I), 1),
    ("BIMAT", re.compile(r"\b(sk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|xox[bp]-[A-Za-z0-9-]{20,}|AIza[0-9A-Za-z_-]{30,})\b"), 1),
    ("EMAIL", re.compile(r"\b([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})\b"), 1),
    ("NGAYSINH", re.compile(rf"{DOB_KW}\s*[:\-]?\s*(\d{{1,2}}[/.-]\d{{1,2}}[/.-]\d{{2,4}}|\d{{4}})", re.I), 1),
    ("DIACHI", re.compile(rf"{ADDR_KW}\s*[:\-]\s*([^\n;|]{{6,120}})", re.I), 1),
    ("CCCD", re.compile(rf"{ID_KW}[^\d\n]{{0,20}}?(\d{{12}}|\d{{9}}|[A-Z]\d{{7,8}})(?!\d)", re.I), 1),
    ("MST", re.compile(rf"{TAX_KW}[^\d\n]{{0,20}}?(\d{{10}}(?:-\d{{3}})?)(?!\d)", re.I), 1),
    ("STK", re.compile(rf"{BANK_KW}[^\d\n]{{0,30}}?(\d(?:[ .-]?\d){{5,18}})(?!\d)", re.I), 1),
    ("THE", re.compile(r"(?<!\d)(\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{1,7})(?!\d)"), 1),
    ("SDT", re.compile(r"(?<![\d+])((?:\+84|84|0)[ .-]?[35789]\d(?:[ .-]?\d){7})(?!\d)"), 1),
    ("SDT", re.compile(r"(?<![\d+])((?:\+84[ .-]?|0)2\d{1,2}(?:[ .-]?\d){7,8})(?!\d)"), 1),
    ("CCCD", re.compile(r"(?<!\d)(0\d{11})(?!\d)"), 1),
    ("BIENSO", re.compile(r"(?<![\w])(\d{2}[A-Z]{1,2}\d?[- ]?\d{3}\.?\d{2})(?![\w])"), 1),
    ("TEN", re.compile(rf"(?<![\w]){TITLE_PREFIX}\s+((?:{CAP_WORD})(?:\s+{CAP_WORD}){{0,3}})"), 1),
    ("TEN", re.compile(rf"(?<![\w])((?:{'|'.join(SURNAMES)})(?:\s+{CAP_WORD}){{1,3}})"), 1),
]

COLUMN_TYPES = [
    ("TEN", r"họ tên|ho ten|họ và tên|tên khách|ten khach|khách hàng|khach hang|người liên hệ|nguoi lien he|full ?name|customer|contact"),
    ("SDT", r"sđt|sdt|điện thoại|dien thoai|phone|mobile|di động|di dong"),
    ("EMAIL", r"e-?mail|thư điện tử"),
    ("STK", r"stk|số tài khoản|so tai khoan|tài khoản|tai khoan|bank account|account"),
    ("CCCD", r"cccd|cmnd|căn cước|can cuoc|định danh|dinh danh|id card|passport|hộ chiếu"),
    ("DIACHI", r"địa chỉ|dia chi|address"),
    ("MST", r"mst|mã số thuế|ma so thue|tax"),
    ("NGAYSINH", r"ngày sinh|ngay sinh|dob|birth"),
]


def strip_accents(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D")


def norm_key(kind: str, value: str) -> str:
    if kind in ("SDT", "STK", "CCCD", "THE", "MST"):
        d = re.sub(r"\D", "", value)
        if kind == "SDT" and d.startswith("84"):
            d = "0" + d[2:]
        return d
    return strip_accents(" ".join(value.split())).casefold()


def trim_name(val: str, surname_first: bool) -> str:
    """Giữ các từ viết hoa chữ đầu liên tiếp; tên theo họ cần tối thiểu 2 từ."""
    kept = []
    for w in val.split():
        if not w[0].isupper():
            break
        kept.append(w)
    if surname_first and len(kept) < 2:
        return ""
    return " ".join(kept)


def luhn_ok(digits: str) -> bool:
    total, alt = 0, False
    for ch in reversed(digits):
        n = int(ch)
        if alt:
            n = n * 2 - 9 if n > 4 else n * 2
        total += n
        alt = not alt
    return total % 10 == 0


def valid(kind: str, value: str) -> bool:
    d = re.sub(r"\D", "", value)
    if kind == "THE":
        return 13 <= len(d) <= 19 and luhn_ok(d)
    if kind == "CCCD" and len(d) == 12 and not re.search(ID_KW, value, re.I):
        return 1 <= int(d[:3]) <= 96 and d[3] in "0123"
    if kind == "STK":
        return 6 <= len(d) <= 19
    if kind == "TEN":
        return len(value) >= 2 and value.split()[0].lower() not in {"công", "cong", "phòng", "phong", "ban", "team"}
    return True


class Mapper:
    def __init__(self, existing=None):
        self.by_key = {}           # (kind, key) -> token
        self.token_to_value = OrderedDict()
        self.counters = Counter()
        if existing:
            for tok, info in existing.get("entries", {}).items():
                kind = tok.split("_")[0].lstrip("[")
                self.token_to_value[tok] = info["value"]
                for alias in [info["value"]] + info.get("aliases", []):
                    self.by_key[(kind, norm_key(kind, alias))] = tok
                n = int(re.sub(r"\D", "", tok.split("_")[-1]) or 0)
                self.counters[kind] = max(self.counters[kind], n)
        self.aliases = {}

    def token(self, kind: str, value: str, group_key=None) -> str:
        key = (kind, group_key or norm_key(kind, value))
        if key not in self.by_key:
            self.counters[kind] += 1
            tok = f"[{kind}_{self.counters[kind]:03d}]"
            self.by_key[key] = tok
            self.token_to_value[tok] = value
        tok = self.by_key[key]
        if value != self.token_to_value[tok]:
            self.aliases.setdefault(tok, set()).add(value)
        return tok


DEFAULT_KEEP = ["Thành phố Hồ Chí Minh", "TP. Hồ Chí Minh", "TP Hồ Chí Minh", "Hồ Chí Minh", "Hà Nội", "Đà Nẵng",
                "Hải Phòng", "Cần Thơ", "Việt Nam", "Hà Giang", "Hà Tĩnh", "Cao Bằng", "Lâm Đồng", "Lý Sơn"]


def load_terms(path):
    """Mỗi dòng: một tên riêng; nhiều cách viết của cùng một đối tượng cách nhau bằng '|'.
    Có thể ghi loại ở đầu dòng: 'TEN: Nguyễn Thị Lan|chị Lan' hoặc 'CONGTY: Công ty ABC|ABC'.
    Loại đặc biệt 'GIU: ...' = giữ nguyên, không ẩn (dùng khi công cụ nhận nhầm, ví dụ tên địa danh, tên sản phẩm)."""
    groups = [("GIU", [k]) for k in DEFAULT_KEEP]  # GIU: giữ nguyên, không ẩn (tránh nhận nhầm địa danh là tên)
    if not path:
        return groups
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        kind = "KHAC"
        m = re.match(r"^([A-Z]{2,10})\s*:\s*(.+)$", line)
        if m:
            kind, line = m.group(1), m.group(2)
        variants = [v.strip() for v in line.split("|") if v.strip()]
        if variants:
            groups.append((kind, variants))
    return groups


PLACEHOLDER_RE = re.compile(r"\[[A-Z]{2,10}_\d{3}\]")


def find_spans(text: str, terms):
    user_spans, spans = [], []  # (start, end, kind, value, group_key)
    for kind, variants in terms:
        gk = norm_key(kind, variants[0])
        for v in sorted(variants, key=len, reverse=True):
            # Biến thể có danh xưng ("chị Lan"): khớp cả cụm nhưng chỉ thay phần tên, giữ danh xưng
            first = v.split()[0].rstrip(".").lower() if " " in v else ""
            skip = len(v.split()[0]) + 1 if first in PREFIX_WORDS else 0
            for cand in {v, strip_accents(v)}:
                for m in re.finditer(rf"(?<![\w]){re.escape(cand)}(?![\w])", text, re.I):
                    start = m.start() + skip
                    user_spans.append((start, m.end(), kind, text[start:m.end()], gk))
    for prio, (kind, rx, grp) in enumerate(PATTERNS):
        for m in rx.finditer(text):
            val = m.group(grp).strip().rstrip(".,")
            if kind == "TEN":
                val = trim_name(val, surname_first=rx is PATTERNS[-1][1])
            if not val or not valid(kind, val) or PLACEHOLDER_RE.search(val):
                continue
            start = m.start(grp)
            spans.append((start, start + len(val), kind, val, None))
    # Giải quyết chồng lấn:
    # 1) Tên riêng người dùng khai báo được ưu tiên tuyệt đối.
    # 2) GIU (giữ nguyên) chỉ chặn vùng tự động nằm gọn trong nó (ví dụ "Hà Nội" bị nhận nhầm là tên),
    #    không chặn vùng lớn hơn chứa nó (ví dụ cả dòng địa chỉ có chữ "Hà Nội").
    # 3) Vùng tự động: bắt đầu sớm hơn / dài hơn được giữ.
    keep_spans = [s for s in user_spans if s[2] == "GIU"]
    user_spans = [s for s in user_spans if s[2] != "GIU"]
    spans = [s for s in spans if not any(k[0] <= s[0] and s[1] <= k[1] for k in keep_spans)]
    result = []

    def free(s):
        return all(s[1] <= r[0] or s[0] >= r[1] for r in result)

    for group in (user_spans, spans):
        for s in sorted(group, key=lambda s: (s[0], -(s[1] - s[0]))):
            if free(s):
                result.append(s)
    return sorted(result)


def redact_text(text: str, mapper: Mapper, terms, stats: Counter, column_kind=None):
    if column_kind and text.strip():
        stats[column_kind] += 1
        return mapper.token(column_kind, text.strip())
    out, pos = [], 0
    for start, end, kind, val, gk in find_spans(text, terms):
        out.append(text[pos:start])
        if kind == "GIU":
            out.append(val)
            pos = end
            continue
        out.append(mapper.token(kind, val, gk))
        stats[kind] += 1
        pos = end
    out.append(text[pos:])
    return "".join(out)


def column_kind(header: str):
    h = header.strip().lower()
    for kind, rx in COLUMN_TYPES:
        if re.search(rx, h):
            return kind
    return None


KEEP = "__GIU__"


def redact_rows(rows, mapper, terms, stats, keep_cols=(), col_types=None):
    """keep_cols: tên cột giữ nguyên (không quét). col_types: {tên cột: loại} ép ẩn toàn bộ cột theo loại."""
    if not rows:
        return rows, []
    col_types = col_types or {}
    norm = lambda h: strip_accents(str(h or "")).strip().casefold()
    keep = {norm(k) for k in keep_cols}
    forced = {norm(k): v for k, v in col_types.items()}
    kinds = []
    for h in rows[0]:
        if norm(h) in keep:
            kinds.append(KEEP)
        elif norm(h) in forced:
            kinds.append(forced[norm(h)])
        else:
            kinds.append(column_kind(str(h or "")))
    out = [list(rows[0])]
    for r in rows[1:]:
        new = []
        for i, c in enumerate(r):
            k = kinds[i] if i < len(kinds) else None
            val = str(c) if c is not None else ""
            new.append(val if k == KEEP else redact_text(val, mapper, terms, stats, k))
        out.append(new)
    info = [(rows[0][i], "GIỮ NGUYÊN" if k == KEEP else k) for i, k in enumerate(kinds) if k]
    return out, info


def read_input(path: Path):
    """Trả về list các (tên phần, loại 'text'|'rows', nội dung)."""
    sfx = path.suffix.lower()
    if sfx in (".txt", ".md", ".json", ".log"):
        return [("", "text", path.read_text(encoding="utf-8-sig"))]
    if sfx == ".csv":
        with open(path, encoding="utf-8-sig", newline="") as f:
            return [("", "rows", list(csv.reader(f)))]
    if sfx == ".docx":
        try:
            import docx  # type: ignore
        except ImportError:
            sys.exit("Cần cài python-docx: pip install python-docx")
        d = docx.Document(str(path))
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                parts.append(" | ".join(c.text for c in row.cells))
        return [("", "text", "\n".join(parts))]
    if sfx in (".xlsx", ".xlsm"):
        try:
            import openpyxl  # type: ignore
        except ImportError:
            sys.exit("Cần cài openpyxl: pip install openpyxl")
        wb = openpyxl.load_workbook(str(path), data_only=True)
        res = []
        for ws in wb.worksheets:
            if ws.sheet_state != "visible":
                print(f"LƯU Ý: sheet ẩn '{ws.title}' cũng được xử lý - kiểm tra có cần gửi không.", file=sys.stderr)
            rows = [[("" if v is None else v) for v in row] for row in ws.iter_rows(values_only=True)]
            res.append((ws.title, "rows", rows))
        return res
    sys.exit(f"Định dạng {sfx} chưa hỗ trợ. Hãy xuất ra .txt / .csv / .docx / .xlsx trước.")


def scan(text_parts, terms):
    found = Counter()
    lines = []
    for name, kind, content in text_parts:
        text = content if kind == "text" else "\n".join(",".join(map(str, r)) for r in content)
        for ln, line in enumerate(text.splitlines(), 1):
            for s, e, k, v, _ in find_spans(line, terms):
                if k == "GIU":
                    continue
                found[k] += 1
                masked = v[:2] + "*" * max(1, len(v) - 4) + v[-2:] if len(v) > 4 else "***"
                lines.append(f"  {name + ':' if name else ''}dòng {ln}: {k} ({masked})")
    return found, lines


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--terms", help="File danh sách tên riêng cần ẩn (khách hàng, công ty, dự án...)")
    ap.add_argument("--map", help="Bảng đối chiếu có sẵn để dùng lại mã cũ (giữ mã nhất quán giữa nhiều file)")
    ap.add_argument("-o", "--outdir", help="Thư mục ghi kết quả (mặc định: cùng thư mục file gốc)")
    ap.add_argument("--keep-cols", default="", help="Bảng: các cột giữ nguyên, cách nhau dấu phẩy (ví dụ \"Doanh số,Sản phẩm\")")
    ap.add_argument("--col-type", action="append", default=[],
                    help="Bảng: ép ẩn toàn bộ một cột theo loại, dạng \"Tên cột=LOAI\" (ví dụ \"Mã KH=MAKH\"); dùng nhiều lần được")
    ap.add_argument("--preview", action="store_true", help="Chỉ thống kê, không ghi file")
    ap.add_argument("--scan-only", action="store_true", help="Quét dữ liệu nhạy cảm còn sót, không sửa")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    src = Path(args.input)
    terms = load_terms(args.terms)
    parts = read_input(src)

    if args.scan_only:
        found, lines = scan(parts, terms)
        if not found:
            print("Quét lại: KHÔNG phát hiện dữ liệu nhạy cảm còn sót (theo các mẫu tự động).")
            print("Vẫn cần người đọc lại trước khi dán: mẫu tự động không bắt được mọi trường hợp.")
            return
        print(f"Quét lại: CÒN SÓT {sum(found.values())} mục: " + ", ".join(f"{k}={v}" for k, v in found.items()))
        print("\n".join(lines[:50]))
        sys.exit(1)

    existing = json.loads(Path(args.map).read_text(encoding="utf-8")) if args.map and Path(args.map).exists() else None
    mapper = Mapper(existing)
    stats = Counter()
    outputs, col_info = [], []
    for name, kind, content in parts:
        if kind == "text":
            outputs.append((name, kind, redact_text(content, mapper, terms, stats)))
        else:
            keep_cols = [c.strip() for c in args.keep_cols.split(",") if c.strip()]
            col_types = {}
            for spec in args.col_type:
                if "=" not in spec:
                    sys.exit(f"--col-type phải có dạng \"Tên cột=LOAI\": {spec}")
                col, kind = spec.rsplit("=", 1)
                col_types[col.strip()] = re.sub(r"[^A-Z]", "", strip_accents(kind).upper()) or "KHAC"
            rows, cols = redact_rows(content, mapper, terms, stats, keep_cols, col_types)
            outputs.append((name, kind, rows))
            col_info += [(name, h, k) for h, k in cols]

    print("=== BÁO CÁO ẨN DANH (chỉ số lượng, không hiển thị giá trị) ===")
    labels = {"SDT": "Số điện thoại", "EMAIL": "Email", "CCCD": "CCCD/CMND/hộ chiếu", "STK": "Số tài khoản",
              "THE": "Số thẻ", "MST": "Mã số thuế", "BIENSO": "Biển số xe", "NGAYSINH": "Ngày sinh",
              "DIACHI": "Địa chỉ", "TEN": "Họ tên", "BIMAT": "Mật khẩu/OTP/khoá bí mật", "KHAC": "Tên riêng theo danh sách"}
    for k, v in stats.most_common():
        print(f"- {labels.get(k, k)}: {v} lần thay, {sum(1 for t in mapper.token_to_value if t.startswith('[' + k + '_'))} giá trị khác nhau")
    if not stats:
        print("- Không phát hiện mục nào. Kiểm tra lại bằng mắt và bổ sung danh sách tên riêng (--terms) nếu cần.")
    for name, h, k in col_info:
        action = "giữ nguyên, không quét" if k == "GIỮ NGUYÊN" else f"ẩn danh toàn bộ theo loại {k}"
        print(f"- Cột '{h}'{' (sheet ' + name + ')' if name else ''}: {action}")
    if stats.get("BIMAT"):
        print("CẢNH BÁO: tài liệu chứa mật khẩu/OTP/khoá bí mật. Loại bỏ hẳn khỏi tài liệu, không chỉ che.")

    if args.preview:
        print("\n(Chế độ xem trước: chưa ghi file.)")
        return

    outdir = Path(args.outdir) if args.outdir else src.parent
    outdir.mkdir(parents=True, exist_ok=True)
    stem = "tai_lieu"  # tên file trung tính, tránh lộ tên khách hàng qua tên file
    written = []
    for name, kind, content in outputs:
        suffix = f"_{re.sub(r'[^A-Za-z0-9]+', '_', strip_accents(name))}" if name else ""
        if kind == "text":
            p = outdir / f"{stem}{suffix}_an_danh.txt"
            p.write_text(content, encoding="utf-8")
        else:
            p = outdir / f"{stem}{suffix}_an_danh.csv"
            buf = io.StringIO()
            csv.writer(buf).writerows(content)
            p.write_text(buf.getvalue(), encoding="utf-8-sig")
        written.append(p)

    entries = OrderedDict()
    for tok, val in mapper.token_to_value.items():
        entries[tok] = {"value": val, "aliases": sorted(mapper.aliases.get(tok, []))}
    map_path = Path(args.map) if args.map else outdir / f"{stem}_bang_doi_chieu.json"
    map_path.write_text(json.dumps({"tao_ngay": date.today().isoformat(), "nguon": src.name,
                                    "canh_bao": "TUYỆT ĐỐI KHÔNG dán file này vào AI hay gửi cho người khác.",
                                    "entries": entries}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\nĐã ghi:")
    for p in written:
        print(f"- Bản ẩn danh (dùng để dán vào AI): {p}")
    print(f"- Bảng đối chiếu (GIỮ TRÊN MÁY, KHÔNG DÁN VÀO AI): {map_path}")
    low = str(map_path.resolve()).lower()
    if any(x in low for x in ("onedrive", "dropbox", "google drive", "googledrive", "icloud")):
        print("CẢNH BÁO: bảng đối chiếu đang nằm trong thư mục đồng bộ đám mây. Nên chuyển sang thư mục chỉ có trên máy.")
    print("\nBước tiếp theo: quét lại bằng --scan-only trên bản ẩn danh và đọc lại bằng mắt trước khi dán.")


if __name__ == "__main__":
    main()
