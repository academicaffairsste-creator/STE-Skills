#!/usr/bin/env python3
"""Trích danh sách câu liên quan an toàn từ quy trình gốc (.txt, .md, .docx).

Mục đích: không bỏ sót cảnh báo an toàn khi rút gọn quy trình dài thành
hướng dẫn công việc 1 trang. Mỗi câu có từ khoá an toàn được đánh mã AT01, AT02...
theo thứ tự xuất hiện. Cùng một file gốc luôn cho cùng một danh sách mã, nên
scripts/check_work_instruction.py có thể đối chiếu lại.

Cách dùng:
    python extract_safety.py quy_trinh_goc.docx                 # in bảng ra màn hình
    python extract_safety.py quy_trinh_goc.md -o ds_an_toan.md --json ds_an_toan.json
    python extract_safety.py goc.txt --them-tu "xe nâng,palet"   # thêm từ khoá riêng

Thoát mã 0 nếu chạy được (kể cả khi không tìm thấy câu nào - có in cảnh báo),
mã 1 nếu không đọc được file.
"""
import argparse
import json
import re
import sys
from pathlib import Path

# Từ khoá an toàn (viết thường, dạng "oá/uý" - chuẩn hoá trước khi so).
KEYWORDS = [
    # từ báo hiệu
    "nguy hiểm", "cảnh báo", "chú ý", "lưu ý", "cấm", "không được", "tuyệt đối",
    "bắt buộc", "không tự", "dừng khẩn", "khẩn cấp",
    # đồ bảo hộ
    "bảo hộ", "găng", "kính", "khẩu trang", "mặt nạ", "nút tai", "chụp tai",
    "giày", "ủng", "mũ", "dây an toàn", "tạp dề", "phải đeo", "phải mặc",
    # năng lượng và mối nguy
    "điện", "cầu dao", "tủ điện", "nóng", "bỏng", "nhiệt độ", "áp suất", "áp lực",
    "hoá chất", "dung môi", "axit", "xút", "dễ cháy", "cháy", "nổ", "khói", "khí độc",
    "kẹp", "cuốn", "cán", "dập", "cắt", "dao", "sắc", "quay", "chuyển động", "văng", "bắn",
    "rơi", "trơn", "ồn", "bụi", "rò rỉ", "khoá", "treo thẻ", "liên động",
    # hậu quả và xử lý
    "tai nạn", "thương tích", "chấn thương", "tử vong", "cụt", "đứt tay", "sơ cứu",
    "y tế", "thoát hiểm", "chữa cháy", "hiện trường",
]

_NORMALIZE = {
    "òa": "oà", "óa": "oá", "ỏa": "oả", "õa": "oã", "ọa": "oạ",
    "òe": "oè", "óe": "oé", "ỏe": "oẻ", "õe": "oẽ", "ọe": "oẹ",
    "ùy": "uỳ", "úy": "uý", "ủy": "uỷ", "ũy": "uỹ", "ụy": "uỵ",
}


def normalize(text: str) -> str:
    import unicodedata
    t = unicodedata.normalize("NFC", text).lower()
    for a, b in _NORMALIZE.items():
        t = t.replace(a, b)
    return t


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        try:
            from docx import Document
        except ImportError:
            raise SystemExit("Cần python-docx để đọc .docx: pip install python-docx")
        doc = Document(str(path))
        lines = []
        for p in doc.paragraphs:
            style = (p.style.name if p.style is not None else "").lower()
            # Tiêu đề trong Word được đánh dấu "#" để bỏ qua như tiêu đề Markdown
            lines.append(("# " + p.text) if style.startswith(("heading", "title")) else p.text)
        for table in doc.tables:
            for row in table.rows:
                seen = []
                for cell in row.cells:
                    if cell.text not in seen:
                        seen.append(cell.text)
                lines.append(" | ".join(seen))
        return "\n".join(lines)
    return path.read_text(encoding="utf-8-sig")


LIST_PREFIX = re.compile(r"^\s*(?:[-*+•]\s+|\d+(?:\.\d+)*[.)]?\s+|[a-zđ][.)]\s+)", re.I)


def is_heading(line: str) -> bool:
    s = line.strip()
    if s.startswith("#"):
        return True
    letters = [c for c in s if c.isalpha()]
    return bool(letters) and all(c.isupper() for c in letters)


def split_sentences(line: str):
    parts = re.split(r"(?<=[.!?])\s+(?=[\"“(]?[A-ZÀ-ỸĐ])", line)
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if out and len(p.split()) < 3:
            out[-1] += " " + p
        else:
            out.append(p)
    return out


# Cụm từ chứa từ khoá nhưng không phải mối nguy (bỏ qua khi so khớp từ khoá tương ứng).
FALSE_FRIENDS = {
    "dao": ["cầu dao"],
    "trơn": ["bôi trơn", "trơn tru"],
    "điện": ["điện thoại", "thợ điện", "phòng điện"],
    "cắt": ["cắt giảm", "cắt cử"],
    "khoá": ["khoá học", "từ khoá"],
    "nóng": ["nóng vội"],
    "kính": ["kính gửi", "kính thăm"],
}


def extract(text: str, extra_keywords=None):
    kws = [normalize(k) for k in KEYWORDS + list(extra_keywords or [])]
    patterns = [(k, re.compile(rf"(?<!\w){re.escape(k)}(?!\w)")) for k in kws]

    def hit(k, rx, norm):
        for phrase in FALSE_FRIENDS.get(k, []):
            norm = norm.replace(normalize(phrase), " ")
        return rx.search(norm)

    items = []
    for ln, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or is_heading(raw) or raw.strip().startswith("|---"):
            continue
        line = LIST_PREFIX.sub("", raw).strip()
        for sent in split_sentences(line):
            if len(sent.split()) < 4:
                continue
            norm = normalize(sent)
            found = [k for k, rx in patterns if hit(k, rx, norm)]
            if found:
                items.append({"id": f"AT{len(items) + 1:02d}", "line": ln,
                              "text": sent, "keywords": found})
    return items


def to_markdown(items, source_name: str) -> str:
    out = [f"# Danh sách câu an toàn trích từ: {source_name}", "",
           f"Tổng số: {len(items)} câu. Mỗi mã phải có mặt trong bảng 'Đối chiếu cảnh báo' của bản 1 trang.", "",
           "| Mã | Dòng | Nguyên văn | Từ khoá |", "|---|---|---|---|"]
    for it in items:
        text = it["text"].replace("|", "/")
        out.append(f"| {it['id']} | {it['line']} | {text} | {', '.join(it['keywords'])} |")
    return "\n".join(out) + "\n"


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", help="File quy trình gốc (.txt, .md, .docx)")
    ap.add_argument("-o", "--output", help="Ghi bảng Markdown ra file")
    ap.add_argument("--json", help="Ghi danh sách dạng JSON (dùng cho --safety-list của script kiểm tra)")
    ap.add_argument("--them-tu", default="", help="Từ khoá bổ sung, cách nhau bằng dấu phẩy")
    args = ap.parse_args()

    src = Path(args.source)
    if not src.exists():
        print(f"LỖI: không tìm thấy file {src}")
        sys.exit(1)
    try:
        text = read_text(src)
    except Exception as e:  # file hỏng, sai định dạng
        print(f"LỖI: không đọc được file {src}: {e}")
        sys.exit(1)
    extra = [w.strip() for w in args.them_tu.split(",") if w.strip()]
    items = extract(text, extra)
    md = to_markdown(items, src.name)
    if args.output:
        Path(args.output).write_text(md, encoding="utf-8")
        print(f"Đã ghi: {args.output}")
    else:
        print(md)
    if args.json:
        Path(args.json).write_text(json.dumps({"source": src.name, "items": items}, ensure_ascii=False, indent=2),
                                   encoding="utf-8")
        print(f"Đã ghi: {args.json}")
    if not items:
        print("CẢNH BÁO: không tìm thấy câu an toàn nào. Kiểm tra lại file gốc (ảnh scan? bảng?) hoặc thêm từ khoá bằng --them-tu.")
    else:
        print(f"Tìm thấy {len(items)} câu liên quan an toàn.")


if __name__ == "__main__":
    main()
