#!/usr/bin/env python3
"""Tạo file danh sách tên riêng (dùng cho redact.py --terms) từ danh sách khách hàng / nhân viên / đối tác có sẵn.

Đầu vào: file CSV hoặc XLSX (xuất từ CRM, phần mềm kế toán, danh sách nhân sự).
Chỉ định cột tên người và/hoặc cột tên công ty. Script tự sinh các cách gọi thường gặp trên cùng một dòng
để ra cùng một mã giả:
- Người: "Nguyễn Thị Lan" -> Nguyễn Thị Lan | Nguyen Thi Lan | chị Lan | anh Lan | cô Lan | em Lan | Ms Lan | Mr Lan
  (tên gọi đứng một mình không được thêm, để tránh ẩn nhầm từ thường như "lan truyền").
- Công ty: "Công ty TNHH Thương mại Minh Phát" -> bản đầy đủ | bỏ loại hình ("Minh Phát") | bản không dấu.

Chạy trên máy; file kết quả chứa dữ liệu thật, xử lý như tài liệu nội bộ.

Cách dùng:
    python build_terms.py khach_hang.xlsx --person-col "Họ tên" --company-col "Công ty" -o ten_rieng.txt
    python build_terms.py nhan_vien.csv --person-col "Tên nhân viên" -o ten_rieng.txt --append
"""
import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

PREFIXES = ["anh", "chị", "cô", "chú", "em", "ông", "bà", "Mr", "Ms", "Mrs"]
COMPANY_FORMS = [
    r"công ty\s+(?:tnhh|cổ phần|cp|trách nhiệm hữu hạn)(?:\s+(?:một thành viên|mtv|hai thành viên trở lên))?",
    r"công ty", r"cty\s+(?:tnhh|cp)?", r"doanh nghiệp tư nhân|dntn", r"tập đoàn", r"chi nhánh",
    r"hợp tác xã|htx", r"(?:jsc|co\.?,?\s*ltd\.?|ltd\.?|llc|corp\.?|inc\.?|pte\.?\s*ltd\.?)$",
]
GENERIC = {"thương mại", "dịch vụ", "sản xuất", "xây dựng", "đầu tư", "xuất nhập khẩu", "tm", "dv", "sx", "xnk", "và", "&"}


def strip_accents(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D")


def read_rows(path):
    p = Path(path)
    if p.suffix.lower() == ".csv":
        with open(p, encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        try:
            import openpyxl  # type: ignore
        except ImportError:
            sys.exit("Cần cài openpyxl: pip install openpyxl")
        ws = openpyxl.load_workbook(str(p), data_only=True).worksheets[0]
        rows = list(ws.iter_rows(values_only=True))
        header = [str(h or "").strip() for h in rows[0]]
        return [{header[i]: ("" if v is None else str(v)) for i, v in enumerate(r) if i < len(header)} for r in rows[1:]]
    sys.exit("Chỉ hỗ trợ .csv, .xlsx")


def find_col(rows, name):
    if not rows or not name:
        return None
    for h in rows[0].keys():
        if strip_accents(h).strip().casefold() == strip_accents(name).strip().casefold():
            return h
    sys.exit(f"Không thấy cột '{name}'. Các cột có: {', '.join(rows[0].keys())}")


def person_variants(full):
    full = " ".join(full.split())
    words = full.split()
    if len(words) < 2:
        return [full]
    given = words[-1]
    out = [full, strip_accents(full)]
    out += [f"{p} {given}" for p in PREFIXES]
    if len(words) >= 3:  # tên đệm + tên: "Thị Lan" ít dùng, "Văn Bình" đôi khi dùng
        out.append(" ".join(words[-2:]))
    seen, res = set(), []
    for v in out:
        if v.casefold() not in seen:
            seen.add(v.casefold()); res.append(v)
    return res


def company_variants(full):
    full = " ".join(full.split())
    short = full
    for form in COMPANY_FORMS:
        short = re.sub(rf"^\s*{form}\s*", "", short, flags=re.I)
        short = re.sub(rf"\s*{form}\s*$", "", short, flags=re.I)
    words = short.split()
    while words and " ".join(words[:2]).lower() in GENERIC:
        words = words[2:]
    while words and words[0].lower() in GENERIC:
        words = words[1:]
    core = " ".join(words).strip(" ,.-")
    out = [full, strip_accents(full)]
    if core and core.casefold() != full.casefold() and len(core) >= 3:
        out += [core, strip_accents(core)]
    seen, res = set(), []
    for v in out:
        if v.casefold() not in seen:
            seen.add(v.casefold()); res.append(v)
    return res


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--person-col", help="Tên cột chứa họ tên người")
    ap.add_argument("--company-col", help="Tên cột chứa tên công ty / tổ chức")
    ap.add_argument("-o", "--output", default="ten_rieng.txt")
    ap.add_argument("--append", action="store_true", help="Ghi nối vào file có sẵn")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if not args.person_col and not args.company_col:
        sys.exit("Cần ít nhất --person-col hoặc --company-col")

    rows = read_rows(args.input)
    pc, cc = find_col(rows, args.person_col), find_col(rows, args.company_col)
    lines, seen = [], set()
    for r in rows:
        for col, kind, fn in ((pc, "TEN", person_variants), (cc, "CONGTY", company_variants)):
            if not col:
                continue
            val = (r.get(col) or "").strip()
            if not val or val.casefold() in seen:
                continue
            seen.add(val.casefold())
            lines.append(f"{kind}: " + "|".join(fn(val)))
    mode = "a" if args.append else "w"
    with open(args.output, mode, encoding="utf-8") as f:
        if not args.append:
            f.write("# Tạo tự động từ danh sách - CHỨA DỮ LIỆU THẬT, giữ trên máy, không dán vào AI\n")
            f.write("# Rà lại: xoá cách gọi có thể trùng từ thông dụng, thêm biệt danh nếu có\n")
        f.write("\n".join(lines) + "\n")
    n_p = sum(1 for l in lines if l.startswith("TEN:"))
    print(f"Đã ghi {len(lines)} đối tượng ({n_p} người, {len(lines) - n_p} công ty) -> {args.output}")
    print("Lưu ý: file này chứa dữ liệu thật. Không dán vào AI, xoá khi xong việc.")


if __name__ == "__main__":
    main()
