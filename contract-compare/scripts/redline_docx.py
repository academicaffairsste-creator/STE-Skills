#!/usr/bin/env python3
"""Tạo file Word so sánh có đánh dấu giữa 2 phiên bản hợp đồng (giống bản "track changes" để đọc).

- Chữ bị xoá ở bản mới: gạch ngang, màu đỏ.
- Chữ được thêm ở bản mới: gạch chân, màu xanh dương.
- Cuối mỗi đoạn có thay đổi ghi mã [TĐ-xx] khớp với bảng so sánh của compare_contracts.py.
- Đầu file có chú giải và thông tin 2 phiên bản.

Lưu ý: đây là bản đọc để rà soát, KHÔNG phải tài liệu ký. Bản ký luôn là file chính thức đã chốt.

Cách dùng:
    python redline_docx.py ban_cu.docx ban_moi.docx -o so_sanh_danh_dau.docx
    python redline_docx.py v1.md v2.md -o so_sanh.docx --only-changes
Mã thoát: 0 = tạo file thành công, 1 = lỗi.
"""
import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from compare_contracts import compare_files  # noqa: E402

RED = (0xC0, 0x00, 0x00)
BLUE = (0x00, 0x4E, 0xC2)
GREY = (0x80, 0x80, 0x80)


def build(old, new, out, font="Times New Roman", size=13, only_changes=False, ignore_case=False):
    try:
        from docx import Document
        from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_UNDERLINE
        from docx.oxml.ns import qn
        from docx.shared import Cm, Pt, RGBColor
    except ImportError:
        sys.exit("Cần cài python-docx: pip install python-docx")

    result, merged = compare_files(old, new, ignore_case)
    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = Cm(2), Cm(2), Cm(3), Cm(2)
    st = doc.styles["Normal"]
    st.font.name, st.font.size = font, Pt(size)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    st.paragraph_format.space_after = Pt(4)

    def run(p, text, tag=None, bold=False, color=None, small=False):
        r = p.add_run(text)
        r.bold = bold or None
        if tag == "del":
            r.font.strike = True
            r.font.color.rgb = RGBColor(*RED)
        elif tag == "ins":
            r.font.underline = WD_UNDERLINE.SINGLE
            r.font.color.rgb = RGBColor(*BLUE)
        if color:
            r.font.color.rgb = RGBColor(*color)
        if small:
            r.font.size = Pt(size - 3)
        return r

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run(p, "BẢN SO SÁNH CÓ ĐÁNH DẤU GIỮA HAI PHIÊN BẢN HỢP ĐỒNG", bold=True)
    for line in (f"Bản cũ: {result['ban_cu']} ({result['so_dieu_cu']} Điều)",
                 f"Bản mới: {result['ban_moi']} ({result['so_dieu_moi']} Điều)",
                 f"Ngày lập: {date.today().strftime('%d/%m/%Y')} - Tổng số thay đổi: {len(result['thay_doi'])}"):
        doc.add_paragraph(line)
    p = doc.add_paragraph()
    run(p, "Chú giải: ", bold=True)
    run(p, "chữ bị xoá", "del")
    run(p, " = có ở bản cũ, bị bỏ ở bản mới; ")
    run(p, "chữ được thêm", "ins")
    run(p, " = mới xuất hiện ở bản mới; ")
    run(p, "[TĐ-xx]", color=GREY)
    run(p, " = mã thay đổi trong bảng so sánh. Bản này chỉ để rà soát, không dùng để ký.")
    if result["doi_so_dieu"]:
        doc.add_paragraph("Đánh lại số Điều: " + ", ".join(f"{k} → {v}" for k, v in result["doi_so_dieu"].items()))
    doc.add_paragraph("_" * 40)

    for item in merged:
        changed = bool(item["ids"]) or any(t for _, t in item["segments"])
        if only_changes and not changed and not item["heading"]:
            continue
        p = doc.add_paragraph()
        first = True
        for text, tag in item["segments"]:
            if not text:
                continue
            if not first:
                run(p, " ")
            run(p, text, tag, bold=item["heading"])
            first = False
        if item["ids"]:
            run(p, "  [" + ", ".join(dict.fromkeys(item["ids"])) + "]", color=GREY, small=True)
    doc.save(out)
    Document(out)  # mở lại để chắc chắn file hợp lệ
    return result


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ban_cu")
    ap.add_argument("ban_moi")
    ap.add_argument("-o", "--output", default="so_sanh_danh_dau.docx")
    ap.add_argument("--font", default="Times New Roman")
    ap.add_argument("--size", type=float, default=13)
    ap.add_argument("--only-changes", action="store_true", help="Chỉ in tiêu đề Điều và các đoạn có thay đổi")
    ap.add_argument("--ignore-case", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    for p in (args.ban_cu, args.ban_moi):
        if not Path(p).exists():
            print(f"LỖI: không tìm thấy file {p}")
            sys.exit(1)
    result = build(args.ban_cu, args.ban_moi, args.output, args.font, args.size, args.only_changes, args.ignore_case)
    print(f"Đã tạo: {args.output} ({len(result['thay_doi'])} thay đổi được đánh dấu)")


if __name__ == "__main__":
    main()
