#!/usr/bin/env python3
"""Kiểm tra biên bản họp (markdown) theo mẫu assets/bien-ban-template.md.

Kiểm tra:
1. Đủ các mục bắt buộc.
2. Không còn chỗ trống dạng {…} của mẫu.
3. Mỗi dòng Kế hoạch hành động có người phụ trách và hạn chót
   (hạn chót dạng dd/mm/yyyy hoặc "Chưa xác định"; người phụ trách khác rỗng).
4. Nếu có "Chưa rõ" / "Chưa xác định" / "(cần nghe lại)" thì mục Cần xác nhận không được là "Không có".

Cách dùng:
    python check_minutes.py bien_ban.md
Thoát với mã 0 nếu đạt, 1 nếu có lỗi.
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

REQUIRED = [
    "Thành phần tham dự",
    "Nội dung trao đổi",
    "Kết luận",
    "Kế hoạch hành động",
    "Vấn đề còn mở",
    "Cần xác nhận",
]
DATE_RE = re.compile(r"^\d{2}/\d{2}/\d{4}$")
UNCERTAIN = ("Chưa rõ", "Chưa xác định", "(cần nghe lại)")


def section(text: str, title: str) -> str:
    m = re.search(rf"^#+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^#+ |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def table_rows(block: str):
    rows = [l.strip() for l in block.splitlines() if l.strip().startswith("|")]
    if len(rows) < 2:
        return None, []
    header = [c.strip() for c in rows[0].strip("|").split("|")]
    data = [[c.strip() for c in r.strip("|").split("|")] for r in rows[2:]]
    return header, data


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bien_ban", help="File biên bản markdown")
    args = ap.parse_args()
    text = Path(args.bien_ban).read_text(encoding="utf-8")
    errors, warnings = [], []

    for title in REQUIRED:
        if not re.search(rf"^#+[^\n]*{re.escape(title)}", text, re.M):
            errors.append(f"Thiếu mục bắt buộc: {title}")

    leftovers = re.findall(r"\{[^{}\n]{1,60}\}", text)
    if leftovers:
        errors.append(f"Còn {len(leftovers)} chỗ trống của mẫu chưa điền, ví dụ: {leftovers[0]}")

    header, rows = table_rows(section(text, "Kế hoạch hành động"))
    if header is None:
        errors.append("Mục Kế hoạch hành động không có bảng.")
    else:
        def col(name):
            for i, h in enumerate(header):
                if name.lower() in h.lower():
                    return i
            return None
        i_owner, i_due, i_task = col("phụ trách"), col("hạn"), col("việc")
        if i_owner is None or i_due is None:
            errors.append("Bảng Kế hoạch hành động thiếu cột Người phụ trách hoặc Hạn chót.")
        else:
            for n, r in enumerate(rows, 1):
                if len(r) <= max(i_owner, i_due):
                    errors.append(f"Dòng hành động {n}: thiếu ô.")
                    continue
                task = r[i_task] if i_task is not None and i_task < len(r) else f"dòng {n}"
                if not r[i_owner] or r[i_owner] in ("-", "?"):
                    errors.append(f"'{task}': chưa có người phụ trách (ghi 'Chưa rõ' nếu không xác định).")
                due = r[i_due]
                if due != "Chưa xác định":
                    core = due.split()[0] if due else ""
                    if not DATE_RE.match(core):
                        errors.append(f"'{task}': hạn chót '{due}' không đúng dạng dd/mm/yyyy hoặc 'Chưa xác định'.")
                    else:
                        try:
                            datetime.strptime(core, "%d/%m/%Y")
                        except ValueError:
                            errors.append(f"'{task}': ngày '{core}' không tồn tại.")
            if not rows:
                warnings.append("Bảng Kế hoạch hành động không có dòng nào - kiểm tra lại có bỏ sót việc không.")

    confirm = section(text, "Cần xác nhận").strip()
    body_without_confirm = text.replace(confirm, "") if confirm else text
    if any(u in body_without_confirm for u in UNCERTAIN):
        if not confirm or confirm.lstrip("- ").startswith("Không có"):
            errors.append("Có mục 'Chưa rõ'/'Chưa xác định'/'(cần nghe lại)' nhưng mục Cần xác nhận đang trống.")

    sys.stdout.reconfigure(encoding="utf-8")
    for w in warnings:
        print("CẢNH BÁO:", w)
    if errors:
        for e in errors:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi)")
        sys.exit(1)
    print("Kết quả: ĐẠT")


if __name__ == "__main__":
    main()
