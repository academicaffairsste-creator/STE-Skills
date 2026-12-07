#!/usr/bin/env python3
"""Tạo file Word song ngữ 2 cột (Bản gốc | Bản dịch) từ bản gốc và bản dịch đã ghép đoạn tương ứng.

Hai file đầu vào là văn bản/markdown, mỗi đoạn cách nhau một dòng trống, số đoạn hai bên phải bằng nhau
(đúng cách làm ở Bước 4 của skill: giữ nguyên cấu trúc đoạn). Nếu lệch, script báo vị trí lệch đầu tiên và dừng.
Tiêu đề điều khoản (Article/Điều/Section/Mục...) được in đậm và tô nền để dễ dò.

Cần: python-docx

Cách dùng:
    python build_bilingual_docx.py work/source.md work/ban_dich.md -o Hop-dong-song-ngu.docx
        [--title "HỢP ĐỒNG CUNG CẤP - BẢN SONG NGỮ"] [--note "Bản dịch tham khảo, không thay thế bản dịch công chứng."]
"""
import argparse
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt
except ImportError:
    sys.exit("Cần cài python-docx: pip install python-docx")

HEADING_RE = re.compile(r"^\s*((ARTICLE|Article|SECTION|Section|CLAUSE|Clause|EXHIBIT|Exhibit|SCHEDULE|Schedule|APPENDIX|Appendix|ĐIỀU|Điều|MỤC|Mục|PHỤ LỤC|Phụ lục)\s+[\dIVXLCA-Z]+)")


def paragraphs(path):
    return [p.strip() for p in re.split(r"\n\s*\n", Path(path).read_text(encoding="utf-8-sig")) if p.strip()]


def shade(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("target")
    ap.add_argument("-o", "--output", default="song_ngu.docx")
    ap.add_argument("--title", default="BẢN DỊCH SONG NGỮ")
    ap.add_argument("--note", default="Bản dịch phục vụ việc hiểu và đàm phán, không thay thế bản dịch công chứng.")
    ap.add_argument("--headers", default="Bản gốc|Bản dịch", help="Tiêu đề 2 cột, cách nhau bằng |")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    src, tgt = paragraphs(args.source), paragraphs(args.target)
    if len(src) != len(tgt):
        n = min(len(src), len(tgt))
        first = next((i for i in range(n) if bool(HEADING_RE.match(src[i])) != bool(HEADING_RE.match(tgt[i]))), n)
        print(f"LỖI: số đoạn khác nhau (gốc {len(src)}, dịch {len(tgt)}). Lệch từ khoảng đoạn {first + 1}:")
        print(f"  Gốc : {src[first][:80] if first < len(src) else '(hết)'}")
        print(f"  Dịch: {tgt[first][:80] if first < len(tgt) else '(hết)'}")
        sys.exit(1)

    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(1.8))
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(args.title); r.bold = True; r.font.size = Pt(14)
    if args.note:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(args.note); r.italic = True; r.font.size = Pt(9)

    h1, h2 = (args.headers.split("|") + ["Bản dịch"])[:2]
    table = doc.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    width = (sec.page_width - sec.left_margin - sec.right_margin) // 2
    for i, h in enumerate((h1, h2)):
        c = table.rows[0].cells[i]
        c.width = width
        c.paragraphs[0].add_run(h).bold = True
        shade(c, "D9E2F3")
    for a, b in zip(src, tgt):
        row = table.add_row().cells
        is_head = bool(HEADING_RE.match(a)) or bool(HEADING_RE.match(b))
        for c, text in ((row[0], a), (row[1], b)):
            c.width = width
            run = c.paragraphs[0].add_run(text)
            if is_head:
                run.bold = True
                shade(c, "F2F2F2")
    doc.save(args.output)
    Document(args.output)
    print(f"Đã tạo {args.output}: {len(src)} cặp đoạn.")


if __name__ == "__main__":
    main()
