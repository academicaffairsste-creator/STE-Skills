#!/usr/bin/env python3
"""Dựng file Word (.docx) văn bản hành chính đúng bố cục thể thức (tham khảo Nghị định 30/2020/NĐ-CP).

Đầu vào: một file dữ liệu
  - .json : các trường như mô tả bên dưới, hoặc
  - .md   : phần frontmatter (giữa hai dòng ---) chứa các trường, phần thân là nội dung văn bản
            (mỗi đoạn cách nhau một dòng trống).

Các trường chính:
  loai               thong-bao | quyet-dinh | cong-van | to-trinh | giay-moi | bien-ban | ke-hoach | khac
  ten_loai           (khi loai = khac) ví dụ "QUY CHẾ", "BÁO CÁO"
  co_quan_chu_quan   tên cơ quan/tổ chức chủ quản (nếu có, ví dụ tổng công ty mẹ)
  co_quan            tên cơ quan/tổ chức ban hành (dấu | để chủ động xuống dòng)
  so, ky_hieu        "05" và "TB-MP"  -> "Số: 05/TB-MP"  (công văn: "MP-HCNS", không có tên loại)
  dia_danh, ngay     "Hà Nội", "05/01/2027" -> "Hà Nội, ngày 05 tháng 01 năm 2027"
  trich_yeu          "Về việc ..." (công văn: tự thêm "V/v" nếu thiếu)
  kinh_gui           danh sách nơi nhận chính (công văn, tờ trình, giấy mời nếu cần)
  tham_quyen         (quyết định) ví dụ "GIÁM ĐỐC CÔNG TY CỔ PHẦN ..."
  can_cu             danh sách căn cứ (in nghiêng)
  noi_dung           danh sách đoạn văn (file .md: lấy từ phần thân)
  quyen_han_ky       KT. / TL. / TUQ. / TM. / Q. ... ví dụ "KT. GIÁM ĐỐC" (để trống nếu ký trực tiếp)
  chuc_vu, nguoi_ky  chức vụ và họ tên người ký
  ky_trai            (biên bản) {"chuc_vu": "THƯ KÝ", "nguoi_ky": "..."} - chữ ký cột trái
  noi_nhan           danh sách nơi nhận, dòng cuối "Lưu: VT, ..."
  hien_ngay_dau      true/false - in địa danh, ngày ở phần đầu (mặc định true)

Cách dùng:
    python build_admin_docx.py du_lieu.json -o van_ban.docx [--size 14]
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

try:
    from docx import Document
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt
except ImportError:  # pragma: no cover
    Document = None

FONT = "Times New Roman"
QUOC_HIEU = "CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM"
TIEU_NGU = "Độc lập - Tự do - Hạnh phúc"
TEN_LOAI = {
    "thong-bao": ("THÔNG BÁO", "TB"),
    "quyet-dinh": ("QUYẾT ĐỊNH", "QĐ"),
    "cong-van": ("", ""),
    "to-trinh": ("TỜ TRÌNH", "TTr"),
    "giay-moi": ("GIẤY MỜI", "GM"),
    "bien-ban": ("BIÊN BẢN", "BB"),
    "ke-hoach": ("KẾ HOẠCH", "KH"),
    "khac": ("", ""),
}
LIST_KEYS = {"kinh_gui", "can_cu", "noi_dung", "noi_nhan"}


# ---------------------------------------------------------------- đọc dữ liệu
def _scalar(v: str):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    return v


def parse_frontmatter_md(text: str) -> dict:
    """Frontmatter tối giản: key: value, danh sách '  - mục', đối tượng con 1 cấp '  khoa: gia_tri'."""
    text = text.lstrip("﻿")
    if not text.startswith("---"):
        raise ValueError("File .md phải bắt đầu bằng frontmatter '---'")
    end = text.find("\n---", 3)
    if end < 0:
        raise ValueError("Frontmatter thiếu dòng '---' đóng")
    head, body = text[3:end], text[end + 4:]
    data, cur = {}, None
    for raw in head.splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        m_item = re.match(r"^\s+-\s+(.*)$", raw)
        m_sub = re.match(r"^\s+([A-Za-z_]+):\s*(.*)$", raw)
        m_key = re.match(r"^([A-Za-z_]+):\s*(.*)$", raw)
        if m_item and cur:
            if not isinstance(data.get(cur), list):
                data[cur] = []
            data[cur].append(_scalar(m_item.group(1)))
        elif m_sub and cur:
            if not isinstance(data.get(cur), dict):
                data[cur] = {}
            data[cur][m_sub.group(1)] = _scalar(m_sub.group(2))
        elif m_key:
            cur = m_key.group(1)
            val = m_key.group(2)
            data[cur] = _scalar(val) if val.strip() else None
    paras = [p.strip() for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]
    lines = []
    for p in paras:
        # mỗi đoạn có thể gồm nhiều dòng gạch đầu dòng: tách thành từng dòng
        sub = p.splitlines()
        if all(re.match(r"^\s*[-+]\s", s) for s in sub):
            lines.extend(s.strip() for s in sub)
        else:
            lines.append(" ".join(s.strip() for s in sub))
    if lines and not data.get("noi_dung"):
        data["noi_dung"] = lines
    return data


def load_data(path: str) -> dict:
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    if p.suffix.lower() == ".json":
        data = json.loads(text)
    else:
        data = parse_frontmatter_md(text)
    for k in LIST_KEYS:
        v = data.get(k)
        if v is None:
            data[k] = []
        elif isinstance(v, str):
            data[k] = [v]
    data.setdefault("loai", "khac")
    return data


# ---------------------------------------------------------------- tiện ích ngày, số
def parse_date(s: str):
    return datetime.strptime(str(s).strip(), "%d/%m/%Y")


def date_line(dia_danh: str, ngay: str) -> str:
    """Hà Nội, ngày 05 tháng 01 năm 2027 - ngày < 10 và tháng 1, 2 có số 0 phía trước."""
    d = parse_date(ngay)
    day = f"{d.day:02d}"
    month = f"{d.month:02d}" if d.month <= 2 else str(d.month)
    return f"{dia_danh}, ngày {day} tháng {month} năm {d.year}"


def so_ky_hieu(data: dict) -> str:
    so = str(data.get("so", "") or "").strip()
    if so.isdigit() and int(so) < 10:
        so = f"{int(so):02d}"
    kh = str(data.get("ky_hieu", "") or "").strip()
    if not so:
        so = "      "  # để trống cho văn thư cấp số
    return f"Số: {so}/{kh}"


def ten_loai(data: dict) -> str:
    loai = data.get("loai", "khac")
    if data.get("ten_loai"):
        return str(data["ten_loai"]).upper()
    return TEN_LOAI.get(loai, ("", ""))[0]


# ---------------------------------------------------------------- tiện ích docx
def set_run_font(run, size, bold=False, italic=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rpr = run._r.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), FONT)


def para(container, text="", size=14, bold=False, italic=False, align="center",
         space_before=0, space_after=0, first_indent=None, line=1.0, left_indent=None):
    p = container.add_paragraph()
    fmt = p.paragraph_format
    fmt.alignment = {"center": WD_ALIGN_PARAGRAPH.CENTER, "left": WD_ALIGN_PARAGRAPH.LEFT,
                     "justify": WD_ALIGN_PARAGRAPH.JUSTIFY, "right": WD_ALIGN_PARAGRAPH.RIGHT}[align]
    fmt.space_before = Pt(space_before)
    fmt.space_after = Pt(space_after)
    fmt.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    fmt.line_spacing = line
    if first_indent is not None:
        fmt.first_line_indent = Cm(first_indent)
    if left_indent is not None:
        fmt.left_indent = Cm(left_indent)
    if text:
        add_rich(p, text, size, bold, italic)
    return p


def add_rich(p, text, size, bold=False, italic=False):
    """Hỗ trợ **đậm** và *nghiêng* trong một dòng."""
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            set_run_font(p.add_run(part[2:-2]), size, True, italic)
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            set_run_font(p.add_run(part[1:-1]), size, bold, True)
        else:
            set_run_font(p.add_run(part), size, bold, italic)


def rule(container, length_cm, box_cm):
    """Đường kẻ ngang nét liền, căn giữa, dài length_cm trong vùng rộng box_cm."""
    p = container.add_paragraph()
    side = max((box_cm - length_cm) / 2, 0)
    fmt = p.paragraph_format
    fmt.left_indent = Cm(side)
    fmt.right_indent = Cm(side)
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(2)
    fmt.line_spacing = Pt(2)
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "000000")):
        bottom.set(qn(k), v)
    bdr.append(bottom)
    ppr.append(bdr)
    return p


def no_border_table(doc, rows, widths_cm):
    t = doc.add_table(rows=rows, cols=len(widths_cm))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblpr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tblpr.append(borders)
    mar = OxmlElement("w:tblCellMar")
    for edge in ("left", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:w"), "40")
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblpr.append(mar)
    for row in t.rows:
        for i, w in enumerate(widths_cm):
            row.cells[i].width = Cm(w)
    for i, w in enumerate(widths_cm):
        t.columns[i].width = Cm(w)
    return t


def drop_first_empty(cell):
    """Ô mới có sẵn 1 đoạn trống ở đầu; xoá nó sau khi đã thêm nội dung."""
    first = cell.paragraphs[0]
    if not first.text and len(cell.paragraphs) > 1:
        first._p.getparent().remove(first._p)


def add_page_number_header(section, size):
    section.different_first_page_header_footer = True
    p = section.header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    set_run_font(run, size)
    for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


# ---------------------------------------------------------------- dựng văn bản
def build(data: dict, out: str, size: float = 14):
    if Document is None:
        sys.exit("Cần cài python-docx: pip install python-docx")
    loai = data.get("loai", "khac")
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)
    sec.left_margin, sec.right_margin = Cm(3), Cm(2)
    add_page_number_header(sec, size)
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(size)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    LEFT, RIGHT = 6.0, 10.2
    # ---- Phần đầu: bảng 2 cột x 2 dòng, không viền
    t = no_border_table(doc, 2, [LEFT, RIGHT])
    c = t.cell(0, 0)
    for key, bold in (("co_quan_chu_quan", False), ("co_quan", True)):
        for part in re.split(r"\s*[|\n]\s*", str(data.get(key) or "")):
            if part:
                para(c, part.upper(), 13, bold=bold)
    rule(c, 2.2, LEFT)
    drop_first_empty(c)

    c = t.cell(0, 1)
    para(c, QUOC_HIEU, 13, bold=True)
    para(c, TIEU_NGU, 14, bold=True)
    rule(c, 6.2, RIGHT)
    drop_first_empty(c)

    c = t.cell(1, 0)
    para(c, so_ky_hieu(data), 13, space_before=4)
    if loai == "cong-van":
        ty = str(data.get("trich_yeu", "")).strip()
        if not ty.lower().startswith("v/v"):
            ty = "V/v " + ty[0].lower() + ty[1:] if ty else "V/v"
        para(c, ty, 12, space_before=4)
    drop_first_empty(c)

    c = t.cell(1, 1)
    if data.get("hien_ngay_dau", True) is not False and data.get("ngay"):
        para(c, date_line(data.get("dia_danh", ""), data["ngay"]), 14, italic=True, space_before=4)
    drop_first_empty(c)

    # ---- Tên loại và trích yếu
    tl = ten_loai(data)
    if tl:
        para(doc, tl, 14, bold=True, space_before=18)
        if data.get("trich_yeu"):
            para(doc, str(data["trich_yeu"]), 14, bold=True)
        rule(doc, 4.0, 16)

    # ---- Kính gửi
    kg = [k for k in data.get("kinh_gui", []) if k]
    if kg:
        if len(kg) == 1:
            para(doc, f"Kính gửi: {kg[0]}", 14, space_before=12, space_after=6)
        else:
            para(doc, "Kính gửi:", 14, align="left", left_indent=4.0, space_before=12)
            for k in kg:
                para(doc, f"- {k}", 14, align="left", left_indent=5.0)
            para(doc, "", 6)

    # ---- Thẩm quyền ban hành và căn cứ (quyết định)
    if data.get("tham_quyen"):
        para(doc, str(data["tham_quyen"]).upper(), 14, bold=True, space_before=12, space_after=6)
    for cc in data.get("can_cu", []):
        para(doc, str(cc), size, italic=True, align="justify", first_indent=1.27, space_after=6, line=1.15)
    if loai == "quyet-dinh":
        para(doc, "QUYẾT ĐỊNH:", 14, bold=True, space_before=6, space_after=6)

    # ---- Nội dung
    for line in data.get("noi_dung", []):
        line = str(line)
        m = re.match(r"^(Điều \d+\.)(.*)$", line)
        roman = re.match(r"^([IVXL]+\.)\s", line)
        if m:
            p = para(doc, "", size, align="justify", first_indent=1.27, space_after=6, line=1.15)
            set_run_font(p.add_run(m.group(1)), size, bold=True)
            add_rich(p, m.group(2), size)
        elif roman:
            para(doc, line, size, bold=True, align="justify", first_indent=1.27, space_after=6, line=1.15)
        else:
            para(doc, line, size, align="justify", first_indent=1.27, space_after=6, line=1.15)

    # ---- Phần ký và nơi nhận
    nn = [n for n in data.get("noi_nhan", []) if n]

    def fill_signer(cell, quyen, chuc, ten):
        if quyen:
            para(cell, str(quyen).upper(), 14, bold=True)
        para(cell, str(chuc or "").upper(), 14, bold=True)
        for _ in range(4):
            para(cell, "", 14)
        para(cell, str(ten or ""), 14, bold=True)
        drop_first_empty(cell)

    def fill_noi_nhan(cell):
        p = para(cell, "", 12, align="left")
        set_run_font(p.add_run("Nơi nhận:"), 12, bold=True, italic=True)
        for i, n in enumerate(nn):
            n = str(n).strip()
            if not n.startswith("-"):
                n = "- " + n
            if i == len(nn) - 1 and not n.endswith("."):
                n += "."
            para(cell, n, 11, align="left")
        drop_first_empty(cell)

    para(doc, "", 8)
    ky_trai = data.get("ky_trai")
    if isinstance(ky_trai, dict) and ky_trai:
        t2 = no_border_table(doc, 1, [8, 8])
        fill_signer(t2.cell(0, 0), ky_trai.get("quyen_han_ky"), ky_trai.get("chuc_vu"), ky_trai.get("nguoi_ky"))
        fill_signer(t2.cell(0, 1), data.get("quyen_han_ky"), data.get("chuc_vu"), data.get("nguoi_ky"))
        if nn:
            para(doc, "", 8)
            t3 = no_border_table(doc, 1, [8, 8])
            fill_noi_nhan(t3.cell(0, 0))
    else:
        t2 = no_border_table(doc, 1, [8, 8])
        if nn:
            fill_noi_nhan(t2.cell(0, 0))
        fill_signer(t2.cell(0, 1), data.get("quyen_han_ky"), data.get("chuc_vu"), data.get("nguoi_ky"))

    Path(out).parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="File dữ liệu .json hoặc .md có frontmatter")
    ap.add_argument("-o", "--output", help="File .docx đầu ra (mặc định cùng tên)")
    ap.add_argument("--size", type=float, default=14, help="Cỡ chữ phần nội dung: 13 hoặc 14 (mặc định 14)")
    args = ap.parse_args()
    try:
        data = load_data(args.input)
        if data.get("ngay"):
            parse_date(data["ngay"])
    except (ValueError, json.JSONDecodeError) as e:
        print("LỖI đọc dữ liệu:", e)
        sys.exit(1)
    out = args.output or str(Path(args.input).with_suffix(".docx"))
    build(data, out, args.size)
    print(f"Đã tạo: {out}")


if __name__ == "__main__":
    main()
