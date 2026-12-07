#!/usr/bin/env python3
"""Kiểm tra báo cáo so sánh 2 phiên bản hợp đồng (markdown) theo mẫu assets/bao-cao-so-sanh-template.md.

Kiểm tra:
1. Đủ các mục bắt buộc của mẫu; không còn chỗ trống dạng {...}.
2. Bảng so sánh có đủ 8 cột chuẩn.
3. MỌI thay đổi do compare_contracts.py phát hiện (file JSON, tham số -j) đều có đúng 1 dòng trong bảng;
   không có mã TĐ lạ, không trùng mã.
4. Mỗi dòng: Ảnh hưởng tới bên mình không rỗng; Mức độ là đúng một trong Đỏ / Vàng / Xanh;
   Đề xuất bắt đầu bằng Chấp nhận / Đàm phán / Từ chối.
5. Số đếm trong mục Tóm tắt (Tổng số thay đổi, Đỏ, Vàng, Xanh) khớp với bảng.
6. Mỗi thay đổi mức Đỏ được phân tích trong mục "Phân tích các thay đổi mức Đỏ".
7. Kết luận hợp lý: có thay đổi Đỏ thì không được kết luận "Có thể ký".
8. Mục Lưu ý pháp chế có nhắc pháp chế duyệt.

Cách dùng:
    python check_compare_report.py bao_cao.md -j thay_doi.json
Mã thoát: 0 = đạt, 1 = có lỗi.
"""
import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED = [
    "Thông tin chung",
    "Tóm tắt cho người quyết định",
    "Bảng so sánh chi tiết",
    "Phân tích các thay đổi mức Đỏ",
    "Đề xuất phản hồi đối tác",
    "Điểm cần xác nhận",
    "Lưu ý pháp chế",
]
COLUMNS = ["#", "Vị trí", "Bản cũ", "Bản mới", "Loại thay đổi", "Ảnh hưởng", "Mức độ", "Đề xuất"]
LEVELS = ["Đỏ", "Vàng", "Xanh"]
DECISIONS = ["Chấp nhận", "Đàm phán", "Từ chối"]
CONCLUSIONS = ["Có thể ký", "Ký sau khi đàm phán", "Chưa nên ký"]
ID_RE = re.compile(r"TĐ-\d{2,3}")


def section(text, title):
    m = re.search(rf"^#+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^#{{1,2}} |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def split_row(line):
    cells, buf, esc = [], "", False
    line = line.strip().strip("|")
    for ch in line:
        if ch == "\\" and not esc:
            esc = True
            buf += ch
            continue
        if ch == "|" and not esc:
            cells.append(buf.strip())
            buf = ""
        else:
            buf += ch
        esc = False
    cells.append(buf.strip())
    return cells


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bao_cao", help="Báo cáo so sánh (.md)")
    ap.add_argument("-j", "--json", help="File JSON do compare_contracts.py tạo (nên có để đối chiếu đủ thay đổi)")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    text = Path(args.bao_cao).read_text(encoding="utf-8-sig")
    errors, warnings = [], []

    for t in REQUIRED:
        if not re.search(rf"^#+[^\n]*{re.escape(t)}", text, re.M):
            errors.append(f"Thiếu mục bắt buộc: {t}")
    left = re.findall(r"\{[^{}\n]{1,60}\}", text)
    left = [x for x in left if not x.startswith("{+")]
    if left:
        errors.append(f"Còn {len(left)} chỗ trống chưa điền, ví dụ: {left[0]}")

    # ---- bảng so sánh
    table = section(text, "Bảng so sánh chi tiết")
    lines = [l for l in table.splitlines() if l.strip().startswith("|")]
    rows, header = [], None
    if len(lines) < 2:
        errors.append("Mục Bảng so sánh chi tiết không có bảng.")
    else:
        header = split_row(lines[0])
        for col in COLUMNS:
            if not any(col.lower() in h.lower() for h in header):
                errors.append(f"Bảng so sánh thiếu cột: {col}")
        rows = [split_row(l) for l in lines[2:]]

    def idx(name):
        for i, h in enumerate(header or []):
            if name.lower() in h.lower():
                return i
        return None

    i_id, i_old, i_new, i_eff, i_lvl, i_dec = (idx("#"), idx("Bản cũ"), idx("Bản mới"), idx("Ảnh hưởng"),
                                               idx("Mức độ"), idx("Đề xuất"))
    found, levels = {}, {}
    if header and None not in (i_id, i_eff, i_lvl, i_dec):
        for r in rows:
            if len(r) < len(header):
                errors.append(f"Dòng thiếu ô: {' | '.join(r)[:80]}")
                continue
            m = ID_RE.search(r[i_id])
            if not m:
                errors.append(f"Dòng không có mã TĐ ở cột #: {r[i_id]!r}")
                continue
            cid = m.group(0)
            if cid in found:
                errors.append(f"{cid}: xuất hiện nhiều hơn 1 dòng trong bảng.")
            found[cid] = r
            eff = r[i_eff].strip()
            if not eff or eff in ("-", "?") or len(eff) < 10:
                errors.append(f"{cid}: chưa phân tích Ảnh hưởng tới bên mình.")
            lv = [l for l in LEVELS if l in r[i_lvl]]
            if len(lv) != 1:
                errors.append(f"{cid}: Mức độ '{r[i_lvl]}' phải là đúng một trong Đỏ / Vàng / Xanh.")
            else:
                levels[cid] = lv[0]
            dec = re.sub(r"^[*_\s]+", "", r[i_dec])
            if not any(dec.startswith(d) for d in DECISIONS):
                errors.append(f"{cid}: Đề xuất '{r[i_dec][:40]}' phải bắt đầu bằng Chấp nhận / Đàm phán / Từ chối.")
            elif lv == ["Đỏ"] and dec.startswith("Chấp nhận"):
                warnings.append(f"{cid}: mức Đỏ nhưng đề xuất Chấp nhận - kiểm tra lại hoặc giải thích rõ.")
            for name, i in (("Bản cũ", i_old), ("Bản mới", i_new)):
                if i is not None and not r[i].strip():
                    errors.append(f"{cid}: ô {name} trống (ghi '(không có)' nếu thêm/xoá).")
        if not rows:
            warnings.append("Bảng so sánh không có dòng nào.")

    # ---- đối chiếu với JSON
    if args.json:
        data = json.loads(Path(args.json).read_text(encoding="utf-8"))
        ids = [c["id"] for c in data.get("thay_doi", [])]
        miss = [i for i in ids if i not in found]
        extra = [i for i in found if i not in ids]
        if miss:
            errors.append(f"Thiếu dòng phân tích cho {len(miss)} thay đổi do script phát hiện: {', '.join(miss)}")
        if extra:
            errors.append(f"Bảng có mã không có trong kết quả script: {', '.join(extra)} (chạy lại script hoặc ghi vào mục Điểm cần xác nhận)")
    else:
        warnings.append("Không có file JSON (-j): không đối chiếu được báo cáo đã phủ hết thay đổi chưa.")

    # ---- tóm tắt
    summ = section(text, "Tóm tắt cho người quyết định")
    counts = {l: sum(1 for v in levels.values() if v == l) for l in LEVELS}
    m = re.search(r"Tổng số thay đổi[^\d\n]*(\d+)", summ)
    if not m:
        errors.append("Mục Tóm tắt thiếu dòng 'Tổng số thay đổi: N'.")
    elif found and int(m.group(1)) != len(found):
        errors.append(f"Tóm tắt ghi {m.group(1)} thay đổi nhưng bảng có {len(found)} dòng.")
    for l in LEVELS:
        mm = re.search(rf"{l}\W{{0,4}}(\d+)", summ)
        if mm and levels and int(mm.group(1)) != counts[l]:
            errors.append(f"Tóm tắt ghi {l}: {mm.group(1)} nhưng bảng có {counts[l]} dòng mức {l}.")
        if not mm:
            warnings.append(f"Mục Tóm tắt chưa ghi số lượng mức {l}.")
    concl = re.search(r"Kết luận[^:\n]*:\s*\**\s*([^\n]+)", summ)
    if not concl or not any(c in concl.group(1) for c in CONCLUSIONS):
        errors.append("Mục Tóm tắt thiếu 'Kết luận:' với một trong: " + " / ".join(CONCLUSIONS) + ".")
    elif counts["Đỏ"] and "Có thể ký" in concl.group(1):
        errors.append("Có thay đổi mức Đỏ nhưng kết luận 'Có thể ký'.")

    # ---- phân tích mục Đỏ
    red_sec = section(text, "Phân tích các thay đổi mức Đỏ")
    for cid, lv in levels.items():
        if lv == "Đỏ" and cid not in red_sec:
            errors.append(f"{cid} mức Đỏ nhưng chưa được phân tích trong mục 'Phân tích các thay đổi mức Đỏ'.")
    if not counts["Đỏ"] and red_sec and "Không có" not in red_sec and not ID_RE.search(red_sec):
        warnings.append("Không có thay đổi mức Đỏ: mục phân tích nên ghi 'Không có'.")

    reply = section(text, "Đề xuất phản hồi đối tác")
    for cid, r in found.items():
        if r[i_dec].lstrip("*_ ").startswith(("Đàm phán", "Từ chối")) and cid not in reply:
            warnings.append(f"{cid} cần Đàm phán/Từ chối nhưng chưa có trong mục Đề xuất phản hồi đối tác.")

    legal = section(text, "Lưu ý pháp chế")
    if "pháp chế" not in legal.lower():
        errors.append("Mục Lưu ý pháp chế chưa nhắc pháp chế / người có thẩm quyền duyệt.")

    for w in warnings:
        print("CẢNH BÁO:", w)
    if errors:
        for e in errors:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi)")
        sys.exit(1)
    print(f"Kết quả: ĐẠT ({len(found)} thay đổi; Đỏ {counts['Đỏ']}, Vàng {counts['Vàng']}, Xanh {counts['Xanh']})")


if __name__ == "__main__":
    main()
