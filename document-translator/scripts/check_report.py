#!/usr/bin/env python3
"""Kiểm tra báo cáo dịch và rà soát (theo assets/bao-cao-dich-template.md).

Kiểm tra:
1. Đủ các mục: Tóm tắt nhanh, Bảng rủi ro, Các điểm cần kiểm tra lại, Bản dịch, Bảng thuật ngữ.
2. Đã ghi rõ "Bên của người dùng" (rà rủi ro sai bên là lỗi nghiêm trọng).
3. Không còn {chỗ_điền} của mẫu.
4. Mỗi dòng 🔴/🟡 trong bảng rủi ro có: điều khoản, nguyên văn, lý do, gợi ý sửa, mức ưu tiên hợp lệ.
5. Mỗi điều khoản được nêu ở "Rủi ro quan trọng nhất" phải có dòng tương ứng trong bảng rủi ro.
6. Có câu lưu ý "không phải tư vấn pháp lý".
7. (Tuỳ chọn --source) mọi "Điều/Article x" trong bảng rủi ro phải tồn tại trong tài liệu gốc/bản dịch.

Cách dùng:
    python check_report.py bao_cao.md [--source work/ban_dich.md]
"""
import argparse
import re
import sys
from pathlib import Path

SECTIONS = ["Tóm tắt nhanh", "Bảng rủi ro", "cần kiểm tra lại", "Bản dịch", "Bảng thuật ngữ"]
PRIORITIES = ("Bắt buộc sửa", "Nên sửa", "Có thể nhượng bộ")


def section(text, title):
    m = re.search(rf"^#+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^#{{1,2}} |\Z)", text, re.S | re.M | re.I)
    return m.group(1) if m else ""


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report")
    ap.add_argument("--source", help="Bản gốc hoặc bản dịch để kiểm tra số điều khoản được trích")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    text = Path(args.report).read_text(encoding="utf-8-sig")
    errors, warnings = [], []

    for s in SECTIONS:
        if not re.search(rf"^#+[^\n]*{re.escape(s)}", text, re.M | re.I):
            errors.append(f"Thiếu mục: {s}")
    m = re.search(r"Bên của người dùng\s*\|\s*([^|\n]+)\|", text)
    if not m or not m.group(1).strip() or "{" in m.group(1):
        errors.append("Chưa ghi rõ 'Bên của người dùng' - không được rà rủi ro khi chưa biết bên mình.")
    left = re.findall(r"\{[^{}\n]{1,60}\}", text)
    if left:
        errors.append(f"Còn {len(left)} chỗ trống của mẫu, ví dụ {left[0]}")

    risk = section(text, "Bảng rủi ro")
    rows = [l for l in risk.splitlines() if l.strip().startswith("|") and ("🔴" in l or "🟡" in l or "🟢" in l)]
    clauses_in_table = set()
    for l in rows:
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) < 6:
            errors.append(f"Dòng rủi ro thiếu cột: {l[:60]}")
            continue
        level, clause, quote, why, fix, prio = cells[:6]
        clauses_in_table.add(re.sub(r"\s+", " ", clause))
        if "🟢" in level:
            continue
        for name, val in (("điều khoản", clause), ("nguyên văn", quote), ("lý do", why), ("gợi ý sửa", fix)):
            if not val or val == "-":
                errors.append(f"{clause or '?'}: thiếu {name}")
        if prio not in PRIORITIES:
            errors.append(f"{clause}: mức ưu tiên '{prio}' không hợp lệ (dùng: {', '.join(PRIORITIES)})")
    if not rows:
        warnings.append("Bảng rủi ro không có dòng nào - nếu tài liệu là hợp đồng, kiểm tra lại.")

    top = section(text, "Tóm tắt nhanh")
    for ref in re.findall(r"(Điều\s+\d+(?:\.\d+)*)", top):
        if not any(c.startswith(ref) or ref in c for c in clauses_in_table):
            errors.append(f"Tóm tắt nêu {ref} nhưng bảng rủi ro không có dòng tương ứng")

    if not re.search(r"không phải tư vấn pháp lý", text, re.I):
        errors.append("Thiếu lưu ý 'không phải tư vấn pháp lý'.")

    if args.source:
        src = Path(args.source).read_text(encoding="utf-8-sig")
        existing = set(re.findall(r"(?:Điều|Article|Section|Mục)\s+(\d+(?:\.\d+)*)", src)) | set(re.findall(r"^\s*(\d+\.\d+)\s", src, re.M))
        for c in clauses_in_table:
            for num in re.findall(r"(?:Điều|Article|Section|Mục)\s+(\d+(?:\.\d+)*)", c):
                if num not in existing and num.split(".")[0] not in existing:
                    errors.append(f"Bảng rủi ro trích '{c}' nhưng không thấy trong tài liệu")

    print(f"Dòng rủi ro: {len(rows)} ({sum('🔴' in r for r in rows)} Đỏ, {sum('🟡' in r for r in rows)} Vàng, {sum('🟢' in r for r in rows)} Xanh)")
    for w in warnings:
        print("CẢNH BÁO:", w)
    for e in errors:
        print("LỖI:", e)
    if errors:
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi)")
        sys.exit(1)
    print("\nKết quả: ĐẠT")


if __name__ == "__main__":
    main()
