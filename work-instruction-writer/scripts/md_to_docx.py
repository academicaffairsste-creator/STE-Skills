#!/usr/bin/env python3
"""Chuyển file Markdown thành file Word (.docx) trình bày sạch, dùng được ngay.

Hỗ trợ:
- Tiêu đề #..####, đoạn văn, **đậm**, *nghiêng*, `mã`, ~~gạch~~
- Danh sách gạch đầu dòng / đánh số (lồng nhau theo thụt lề 2-4 dấu cách), ô đánh dấu [ ] / [x]
- Bảng Markdown (dòng tiêu đề in đậm, tô nền), trích dẫn >, khối mã ```, đường kẻ ---
- Khổ A4, lề chuẩn văn bản, phông chữ / cỡ chữ tuỳ chọn, số trang ở chân trang
- Dòng đầu "# ..." thành tiêu đề văn bản (căn giữa, in hoa tuỳ chọn)

Cần: python-docx (pip install python-docx)

Cách dùng:
    python md_to_docx.py input.md -o output.docx [--font "Times New Roman"] [--size 13]
                         [--landscape] [--title-upper] [--no-page-number]
                         [--paper A4|A3] [--compact]
    --paper A3   : in khổ A3 (dán cạnh máy, chữ to hơn khi phóng)
    --compact    : lề hẹp 1,2 cm, giãn dòng 1.0, ít khoảng trắng - để dồn vừa 1 trang
"""
import argparse
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    sys.exit("Cần cài python-docx: pip install python-docx")

INLINE_RE = re.compile(r"(\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|__[^_]+__|\*[^*\s][^*]*\*|_[^_\s][^_]*_|`[^`]+`|~~[^~]+~~)")
LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")


def set_cell_shading(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def add_page_number(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


def add_inline(paragraph, text, base_bold=False):
    pos = 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos:m.start()])
            r.bold = base_bold or None
        tok = m.group(0)
        if tok.startswith("***"):
            r = paragraph.add_run(tok[3:-3]); r.bold = True; r.italic = True
        elif tok.startswith("**") or tok.startswith("__"):
            r = paragraph.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("~~"):
            r = paragraph.add_run(tok[2:-2]); r.font.strike = True
        elif tok.startswith("`"):
            r = paragraph.add_run(tok[1:-1]); r.font.name = "Consolas"
        else:
            r = paragraph.add_run(tok[1:-1]); r.italic = True
            r.bold = base_bold or None
        pos = m.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        r.bold = base_bold or None


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    cells, buf, esc = [], "", False
    for ch in line:
        if ch == "\\" and not esc:
            esc = True
            continue
        if ch == "|" and not esc:
            cells.append(buf.strip()); buf = ""
        else:
            buf += ch
        esc = False
    cells.append(buf.strip())
    return cells


def add_table(doc, rows, usable_width_cm, spacer=True):
    header, body = rows[0], rows[1:]
    ncols = max(len(r) for r in rows)
    table = doc.add_table(rows=1 + len(body), cols=ncols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Độ rộng cột theo độ dài nội dung
    lens = [max(len(r[i]) if i < len(r) else 0 for r in rows) for i in range(ncols)]
    total = sum(max(4, min(l, 60)) for l in lens) or 1
    widths = [Cm(usable_width_cm * max(4, min(l, 60)) / total) for l in lens]
    for ri, row in enumerate([header] + body):
        for ci in range(ncols):
            cell = table.rows[ri].cells[ci]
            cell.width = widths[ci]
            text = row[ci] if ci < len(row) else ""
            p = cell.paragraphs[0]
            parts = re.split(r"<br\s*/?>", text)
            for k, part in enumerate(parts):
                if k:
                    p = cell.add_paragraph()
                add_inline(p, part, base_bold=(ri == 0))
            if ri == 0:
                set_cell_shading(cell, "D9E2F3")
    if spacer:
        doc.add_paragraph()


def convert(md_text, out_path, font, size, landscape, title_upper, page_number, paper="A4", compact=False):
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = (Cm(42.0), Cm(29.7)) if paper == "A3" else (Cm(29.7), Cm(21.0))
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = sec.page_height, sec.page_width
    sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)
    sec.left_margin, sec.right_margin = Cm(3), Cm(2)
    if compact:
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Cm(1.2)
        sec.footer_distance = Cm(0.6)
    usable = (sec.page_width - sec.left_margin - sec.right_margin) / 360000
    if page_number:
        add_page_number(sec)

    for style_name in ("Normal", "List Bullet", "List Bullet 2", "List Bullet 3", "List Number", "List Number 2", "List Number 3", "Quote"):
        try:
            st = doc.styles[style_name]
        except KeyError:
            continue
        st.font.name = font
        st.font.size = Pt(size)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    doc.styles["Normal"].paragraph_format.space_after = Pt(4)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.15
    if compact:
        for style_name in ("Normal", "List Bullet", "List Bullet 2", "List Number", "List Number 2", "Quote"):
            try:
                pf = doc.styles[style_name].paragraph_format
            except KeyError:
                continue
            pf.space_before, pf.space_after, pf.line_spacing = Pt(0), Pt(1), 1.0
    for lvl, sz in ((1, size + 3), (2, size + 1), (3, size), (4, size)):
        st = doc.styles[f"Heading {lvl}"]
        st.font.name = font
        st.font.size = Pt(sz)
        st.font.bold = True
        st.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), font)
        if compact:
            st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(4), Pt(1)

    lines = md_text.splitlines()
    i, first_heading = 0, True
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped.startswith("```"):
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i]); i += 1
            i += 1
            p = doc.add_paragraph()
            r = p.add_run("\n".join(code))
            r.font.name = "Consolas"; r.font.size = Pt(max(9, size - 3))
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            p = doc.add_paragraph()
            pPr = p._p.get_or_add_pPr()
            bdr = OxmlElement("w:pBdr"); bottom = OxmlElement("w:bottom")
            for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "999999")):
                bottom.set(qn(k), v)
            bdr.append(bottom); pPr.append(bdr)
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            text = m.group(2).strip()
            if level == 1 and first_heading:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = p.add_run(text.upper() if title_upper else text)
                r.bold = True; r.font.size = Pt(size + 4)
                first_heading = False
            else:
                h = doc.add_heading(level=min(level, 4))
                add_inline(h, text)
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and TABLE_SEP_RE.match(lines[i + 1]):
            rows = [split_row(lines[i])]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            add_table(doc, rows, usable, spacer=not compact)
            continue
        if stripped.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip()); i += 1
            p = doc.add_paragraph(style="Quote")
            add_inline(p, " ".join(quote))
            continue
        lm = LIST_RE.match(line)
        if lm:
            indent = len(lm.group(1).replace("\t", "    "))
            level = min(indent // 2, 2) if indent < 4 else min(indent // 4 + (1 if indent % 4 else 0), 2)
            numbered = lm.group(2)[0].isdigit()
            text = lm.group(3)
            box = re.match(r"^\[( |x|X)\]\s+(.*)$", text)
            if box:
                text = ("☑ " if box.group(1).lower() == "x" else "☐ ") + box.group(2)
            base = "List Number" if numbered else "List Bullet"
            style = base if level == 0 else f"{base} {level + 1}"
            try:
                p = doc.add_paragraph(style=style)
            except KeyError:
                p = doc.add_paragraph(style=base)
            add_inline(p, text)
            i += 1
            continue
        para = [stripped]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,6}\s|[-*+]\s|\d+[.)]\s|\||>|```)", lines[i].strip()):
            para.append(lines[i].strip()); i += 1
        p = doc.add_paragraph()
        add_inline(p, " ".join(para))

    doc.save(out_path)


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("-o", "--output")
    ap.add_argument("--font", default="Times New Roman")
    ap.add_argument("--size", type=float, default=13)
    ap.add_argument("--landscape", action="store_true", help="Khổ ngang (bảng nhiều cột)")
    ap.add_argument("--title-upper", action="store_true", help="In hoa tiêu đề văn bản")
    ap.add_argument("--no-page-number", action="store_true")
    ap.add_argument("--paper", choices=["A4", "A3"], default="A4", help="Khổ giấy (mặc định A4)")
    ap.add_argument("--compact", action="store_true", help="Lề hẹp, ít khoảng trắng để vừa 1 trang")
    args = ap.parse_args()
    src = Path(args.input)
    out = Path(args.output) if args.output else src.with_suffix(".docx")
    convert(src.read_text(encoding="utf-8-sig"), str(out), args.font, args.size,
            args.landscape, args.title_upper, not args.no_page_number, args.paper, args.compact)
    # Kiểm tra mở lại được
    Document(str(out))
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Đã tạo: {out}")


if __name__ == "__main__":
    main()
