#!/usr/bin/env python3
"""Gom nhiều báo cáo tuần (.docx / .md / .txt / .eml) trong một thư mục thành MỘT văn bản
có đánh dấu nguồn, kèm thống kê để viết bản tóm tắt 1 trang.

Script làm:
1. Đọc từng file: .docx (đoạn văn + bảng), .md, .txt (kể cả email dán vào), .eml.
   Email: giữ người gửi / tiêu đề / ngày, bỏ phần trích thư cũ (dòng bắt đầu bằng ">", "On ... wrote", "-----Original").
2. Gán NHÃN NGUỒN cho mỗi báo cáo = tên gọi của người báo cáo (tìm dòng "Người báo cáo", "Người lập",
   "Họ tên", "From", "Từ"...). Không tìm được thì dùng tên file. Nhãn dùng để trích dẫn: [Ngọc], [Long]...
3. Thống kê: số từ, số trang ước tính, các mục chuẩn có/thiếu (Kết quả, Khó khăn/vướng mắc,
   Kế hoạch tuần tới, Đề xuất/xin ý kiến).
4. Quét từ khoá tiếng Việt: vướng mắc, rủi ro, cần quyết định, điểm sáng, nhận định - kèm số dòng để trích dẫn.
5. So với danh sách người phải nộp (--danh-sach) để biết ai chưa nộp.

Cách dùng:
    python collect_reports.py thu_muc_bao_cao -o gop.md
    python collect_reports.py thu_muc --danh-sach "Ngọc,Long,Tuấn,Hân,Hồng,Thắng" -o gop.md
    python collect_reports.py thu_muc --nhan "02-quang-cao.txt=Long" -o gop.md
Mã thoát: 0 = gom được ít nhất 1 báo cáo; 1 = không có file đọc được.
"""
import argparse
import re
import sys
import unicodedata
from email import policy
from email.parser import BytesParser
from pathlib import Path

SUPPORTED = {".docx", ".md", ".txt", ".eml", ".markdown"}

SECTIONS = {
    "Kết quả": ["kết quả", "đã làm", "đã hoàn thành", "công việc đã", "công việc tuần", "việc đã làm",
                "tiến độ", "số liệu", "thực hiện", "tóm tắt"],
    "Khó khăn / vướng mắc": ["khó khăn", "vướng", "tồn tại", "vấn đề", "trở ngại", "hạn chế"],
    "Kế hoạch tuần tới": ["kế hoạch", "tuần tới", "tuần sau", "tuần 5", "việc sắp tới", "dự kiến tuần"],
    "Đề xuất / xin ý kiến": ["đề xuất", "kiến nghị", "xin ý kiến", "cần hỗ trợ", "cần chị", "cần anh", "đề nghị"],
}

SIGNALS = {
    "Vướng mắc": [r"vướng", r"khó khăn", r"chậm", r"trễ", r"chưa nhận", r"chưa có", r"chưa chốt", r"đang chờ",
                  r"\bchờ\b", r"thiếu", r"quá tải", r"nghỉ việc", r"nghỉ sinh", r"không kịp", r"bị chặn",
                  r"sự cố", r"\blỗi\b", r"làm thêm giờ", r"bảo trì", r"không áp dụng được"],
    "Rủi ro": [r"rủi ro", r"nguy cơ", r"\bnếu\b", r"ảnh hưởng", r"\blo\b", r"có thể", r"hết tiền", r"hết hàng",
               r"lùi", r"tăng phí", r"phạt", r"khiếu nại", r"đánh giá thấp", r"giảm\b(?! giá)"],
    "Cần quyết định": [r"xin (chị|anh|ý kiến|duyệt|phép)", r"cần (chị|anh|sếp)", r"nhờ (chị|anh)", r"(cần|xin|chị|anh) duyệt",
                       r"phê duyệt", r"quyết định", r"\bchốt\b", r"đề xuất", r"kiến nghị", r"mong (chị|anh)"],
    "Điểm sáng": [r"vượt", r"kỷ lục", r"cao nhất", r"\bgấp \d", r"gấp (đôi|khoảng)", r"ghi nhận", r"khen",
                  r"thưởng", r"đạt \d", r"tốt hơn", r"tăng thêm"],
    "Nhận định": [r"\bem nghĩ\b", r"theo em", r"có lẽ", r"có thể do", r"\bchắc\b", r"cảm thấy", r"nhận định",
                  r"đánh giá là", r"dường như"],
}

NAME_PATTERNS = [
    r"người báo cáo", r"người lập", r"người viết", r"họ (và )?tên", r"^from", r"^từ", r"người gửi", r"trưởng nhóm",
]


def strip_accents(s):
    s = s.replace("đ", "d").replace("Đ", "D")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


# ------------------------------------------------------------------ đọc file
def read_docx(path):
    try:
        import docx
    except ImportError:
        sys.exit("Cần python-docx để đọc .docx: pip install python-docx")
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    d = docx.Document(str(path))
    lines = []
    for child in d.element.body.iterchildren():
        tag = child.tag.split("}")[-1]
        if tag == "p":
            p = Paragraph(child, d)
            t = p.text.strip()
            if not t:
                continue
            style = (p.style.name or "").lower() if p.style is not None else ""
            m = re.search(r"(heading|title|tiêu đề)\s*(\d*)", style)
            if m:
                lines.append("#" * (int(m.group(2)) + 1 if m.group(2) else 1) + " " + t)
            else:
                lines.append(t)
        elif tag == "tbl":
            tb = Table(child, d)
            for k, row in enumerate(tb.rows):
                cells, seen = [], []
                for c in row.cells:
                    if any(c._tc is x for x in seen):  # ô gộp: python-docx trả lại cùng một ô nhiều lần
                        continue
                    seen.append(c._tc)
                    cells.append(" ".join(c.text.split()))
                lines.append("| " + " | ".join(cells) + " |")
                if k == 0:
                    lines.append("|" + "---|" * len(cells))
    return lines


def clean_email(lines):
    out = []
    for ln in lines:
        s = ln.strip()
        quote_start = re.match(r"^>?\s*(-{3,}\s*(original message|thư gốc|forwarded)|on .+wrote:|vào .+đã viết:)", s, re.I)
        if quote_start:
            break  # từ đây trở xuống là thư cũ được trích lại
        if s.startswith(">"):
            continue
        out.append(ln)
    # bỏ chữ ký sau dấu "--"
    for i in range(len(out) - 1, -1, -1):
        if out[i].strip() in ("--", "-- "):
            out = out[:i]
            break
    return out


def read_file(path):
    suf = path.suffix.lower()
    if suf == ".docx":
        return read_docx(path), "docx"
    if suf == ".eml":
        msg = BytesParser(policy=policy.default).parse(open(path, "rb"))
        body = msg.get_body(preferencelist=("plain", "html"))
        text = body.get_content() if body else ""
        text = re.sub(r"<[^>]+>", " ", text) if body and body.get_content_type() == "text/html" else text
        head = [f"From: {msg.get('From', '')}", f"Date: {msg.get('Date', '')}", f"Subject: {msg.get('Subject', '')}"]
        return head + clean_email(text.splitlines()), "email"
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-16", "cp1258"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    lines = text.splitlines()
    is_email = any(re.match(r"^(from|từ|to|gửi|subject|tiêu đề)\s*:", l.strip(), re.I) for l in lines[:8])
    if is_email:
        return clean_email(lines), "email"
    return lines, "md" if suf in (".md", ".markdown") else "txt"


# ------------------------------------------------------------------ phân tích
def find_author(lines):
    for ln in lines[:30]:
        s = re.sub(r"[*_#>|]", " ", ln)
        for pat in NAME_PATTERNS:
            m = re.search(rf"(?:^|\s)(?:{pat.lstrip('^')})\s*[:：]\s*(.+)$", s, re.I)
            if not m:
                continue
            value = m.group(1)
            value = re.split(r"\s+[-–]\s+|\s*[(<,;]|\s+[A-ZĐ][\wÀ-ỹ ]{0,20}:", value)[0].strip()
            words = [w for w in value.split() if w[:1].isupper()]
            if 2 <= len(words) <= 5 and len(words) == len(value.split()):
                return " ".join(words)
    return None


def short_label(full, used, fallback):
    label = full.split()[-1] if full else fallback
    if label in used:
        label = f"{label} ({fallback})"
    return label


def is_heading(line):
    s = line.strip()
    if not s or len(s) > 90 or s.startswith("|"):
        return False
    return bool(s.startswith("#") or re.match(r"^(\d+|[IVX]+|[a-z])[.)]\s", s) or s.endswith(":")
                or (s.upper() == s and any(c.isalpha() for c in s)) or re.match(r"^\*\*[^*]+\*\*:?$", s))


def detect_sections(lines):
    found = set()
    for ln in lines:
        if not is_heading(ln):
            continue
        low = ln.lower()
        for name, kws in SECTIONS.items():
            if any(k in low for k in kws):
                found.add(name)
    return found


def scan(lines):
    hits = []
    for i, ln in enumerate(lines, 1):
        s = ln.strip()
        if not s or s.startswith("|---") or is_heading(s) and len(s) < 40:
            continue
        low = s.lower()
        kinds = [k for k, pats in SIGNALS.items() if any(re.search(p, low) for p in pats)]
        if kinds:
            hits.append((i, kinds, s))
    return hits


def word_count(lines):
    return sum(len(re.findall(r"\w+", re.sub(r"[|#*>-]", " ", l))) for l in lines)


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Gom báo cáo tuần của nhóm thành một văn bản có đánh dấu nguồn + thống kê.")
    ap.add_argument("folder", help="Thư mục chứa các báo cáo (.docx/.md/.txt/.eml)")
    ap.add_argument("--danh-sach", default="", help='Tên gọi những người phải nộp, cách nhau dấu phẩy: "Ngọc,Long,..."')
    ap.add_argument("--nhan", default="", help='Đặt nhãn thủ công: "ten_file=Nhãn,ten_file2=Nhãn2"')
    ap.add_argument("--tu-trang", type=int, default=500, help="Số từ ước tính cho 1 trang A4 (mặc định 500)")
    ap.add_argument("-o", "--output", help="Ghi ra file .md (mặc định in ra màn hình)")
    a = ap.parse_args()

    folder = Path(a.folder)
    files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED
                   and not p.name.startswith("~$")) if folder.is_dir() else []
    if not files:
        print(f"LỖI: không có file .docx/.md/.txt/.eml trong {folder}")
        sys.exit(1)
    manual = dict(p.split("=", 1) for p in a.nhan.split(",") if "=" in p)

    reports, used = [], set()
    for f in files:
        try:
            lines, kind = read_file(f)
        except Exception as e:  # file hỏng, có mật khẩu...
            print(f"CẢNH BÁO: không đọc được {f.name}: {e}")
            continue
        lines = [l.rstrip() for l in lines]
        while lines and not lines[-1].strip():
            lines.pop()
        author = find_author(lines)
        label = manual.get(f.name) or short_label(author, used, f.stem)
        used.add(label)
        secs = detect_sections(lines)
        hits = scan(lines)
        reports.append({"file": f.name, "kind": kind, "author": author or "Không rõ", "label": label,
                        "lines": lines, "words": word_count(lines), "secs": secs, "hits": hits})
    if not reports:
        print("LỖI: không đọc được báo cáo nào.")
        sys.exit(1)

    expected = [x.strip() for x in a.danh_sach.split(",") if x.strip()]
    labels_norm = {strip_accents(r["label"]).lower(): r for r in reports}
    missing_people = [p for p in expected if strip_accents(p).lower() not in labels_norm
                      and not any(strip_accents(p).lower() in strip_accents(r["author"]).lower() for r in reports)]

    out = []
    P = out.append
    total_words = sum(r["words"] for r in reports)
    P("# GỘP BÁO CÁO TUẦN - dữ liệu đầu vào cho bản tóm tắt 1 trang")
    P("")
    P(f"- Thư mục: `{folder.name}` - đọc được {len(reports)} báo cáo, tổng {total_words} từ "
      f"(khoảng {total_words / a.tu_trang:.1f} trang).")
    if expected:
        P(f"- Phải nộp: {len(expected)} người. Đã có: {len(expected) - len(missing_people)}. "
          f"Chưa thấy báo cáo của: {', '.join(missing_people) if missing_people else 'Không có'}.")
    P("- Trích dẫn trong bản tóm tắt dùng nhãn nguồn trong ngoặc vuông, ví dụ "
      + ", ".join(f"[{r['label']}]" for r in reports[:3]) + "; số dòng L.. dùng để tra lại câu gốc.")
    P("")
    P("## Thống kê từng báo cáo")
    P("")
    P("| Nhãn | Người báo cáo | File | Dạng | Số từ | Trang (ước tính) | Thiếu mục | Tín hiệu vướng mắc | Tín hiệu cần quyết định |")
    P("|---|---|---|---|---|---|---|---|---|")
    for r in reports:
        miss = [s for s in SECTIONS if s not in r["secs"]]
        nb = sum("Vướng mắc" in k for _, k, _ in r["hits"])
        nd = sum("Cần quyết định" in k for _, k, _ in r["hits"])
        P(f"| [{r['label']}] | {r['author']} | {r['file']} | {r['kind']} | {r['words']} | "
          f"{r['words'] / a.tu_trang:.1f} | {', '.join(miss) if miss else 'Không có'} | {nb} | {nd} |")
    P("")
    short = [r for r in reports if r["words"] < 0.4 * (total_words / len(reports))]
    if short:
        P("Báo cáo ngắn bất thường (dưới 40% độ dài trung bình): " + ", ".join(f"[{r['label']}]" for r in short)
          + " - kiểm tra có thiếu thông tin không.")
        P("")
    if any(r["author"] == "Không rõ" for r in reports):
        P("Có báo cáo không tìm thấy tên người báo cáo - nhãn đang là tên file, hỏi người dùng hoặc dùng --nhan.")
        P("")

    P("## Tín hiệu cần đọc kỹ (quét từ khoá - không thay cho việc đọc toàn văn)")
    P("")
    for kind in SIGNALS:
        rows = [(r["label"], i, s) for r in reports for i, k, s in r["hits"] if kind in k]
        P(f"### {kind} ({len(rows)})")
        P("")
        if not rows:
            P("Không có")
            P("")
            continue
        for lab, i, s in rows:
            s = re.sub(r"\s+", " ", s)
            P(f"- [{lab}] L{i}: {s[:220]}{'...' if len(s) > 220 else ''}")
        P("")

    P("## Toàn văn các báo cáo")
    P("")
    for r in reports:
        P(f"===== NGUỒN [{r['label']}] {r['file']} | {r['author']} | {r['words']} từ =====")
        for i, ln in enumerate(r["lines"], 1):
            if ln.strip():
                P(f"L{i}: {ln}")
        P(f"===== HẾT [{r['label']}] =====")
        P("")

    text = "\n".join(out)
    if a.output:
        Path(a.output).write_text(text, encoding="utf-8")
        print(f"Đã ghi {a.output}: {len(reports)} báo cáo, {total_words} từ. Nhãn: "
              + ", ".join(f"[{r['label']}]={r['file']}" for r in reports))
        if missing_people:
            print("Chưa thấy báo cáo của: " + ", ".join(missing_people))
    else:
        print(text)


if __name__ == "__main__":
    main()
