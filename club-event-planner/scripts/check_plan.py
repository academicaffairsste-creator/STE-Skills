#!/usr/bin/env python3
"""Kiểm tra kế hoạch tổ chức sự kiện CLB (Markdown) theo mẫu assets/ke-hoach-su-kien-template.md.

Kiểm tra (LỖI làm kết quả CHƯA ĐẠT, CẢNH BÁO chỉ để rà lại):
 1. Đủ 12 mục bắt buộc; không còn chỗ trống {…} của mẫu; có dòng "Ngày sự kiện: dd/mm/yyyy".
 2. Cơ cấu ban: mọi ban có trưởng ban; mọi ban xuất hiện trong bảng phân công đều có trong cơ cấu.
 3. Bảng phân công: mọi việc có người phụ trách (R) và hạn chót đúng dd/mm/yyyy; bắt đầu không sau hạn chót;
    hạn chót không sau ngày sự kiện, trừ việc có mốc D+n (sau sự kiện); không còn "CHƯA CÓ".
 4. Cân tải: không thành viên nào vượt ngưỡng (đọc dòng "Ngưỡng tải: N" trong kế hoạch, hoặc --max-load /
    --max-tasks). Tính lại từ bảng phân công, không tin số tự khai.
 5. Kịch bản ngày D: giờ dạng hh:mm tăng dần, mỗi dòng có người phụ trách; cảnh báo nếu giờ + thời lượng
    không khớp dòng sau.
 6. Checklist hậu cần: ít nhất 10 mục dạng "- [ ]".
 7. Ngân sách: có dòng Dự phòng; Số lượng x Đơn giá = Thành tiền; tổng các dòng = dòng Tổng cộng.
 8. Rủi ro: mỗi rủi ro có Mức độ (Cao/Trung bình/Thấp), phương án xử lý và người xử lý; ít nhất 5 rủi ro.
 9. Lịch họp: ngày hợp lệ; có ít nhất 1 buổi trước ngày sự kiện.

Cách dùng:
    python check_plan.py ke_hoach.md [--max-load 9] [--max-tasks 6]
Mã thoát: 0 = ĐẠT, 1 = CHƯA ĐẠT.
"""
import argparse
import re
import sys
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

REQUIRED = [
    "Thông tin chung", "Cơ cấu ban", "Giai đoạn", "Bảng phân công", "Đường găng", "Cân tải",
    "Kịch bản chương trình", "Checklist hậu cần", "Ngân sách", "Rủi ro", "Lịch họp", "Cần xác nhận",
]
DATE_RE = re.compile(r"\b(\d{2})/(\d{2})/(\d{4})\b")
EMPTY = {"", "-", "—", "?", "chua co", "chua ro", "tbd"}


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "")).replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9+]+", " ", s).strip()


def section(text, title):
    m = re.search(rf"^(#+)[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^#{{1,2}} |\Z)", text, re.S | re.M | re.I)
    return m.group(2) if m else ""


def tables(block):
    out, cur = [], []
    for line in block.splitlines() + [""]:
        if line.strip().startswith("|"):
            cur.append(line.strip())
        elif cur:
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in cur]
            if len(rows) >= 2:
                out.append((rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-{2,}:?", c) for c in r if c)]))
            cur = []
    return out


def col(header, *names):
    for i, h in enumerate(header):
        nh = norm(h)
        if any(n in nh for n in names):
            return i
    return None


def cell(r, i):
    return r[i].strip() if i is not None and i < len(r) else ""


def pdate(s):
    m = DATE_RE.search(s or "")
    if not m:
        return None
    try:
        return datetime.strptime(m.group(0), "%d/%m/%Y").date()
    except ValueError:
        return "invalid"


def money(s):
    s = (s or "").replace(" ", "")
    if not re.search(r"\d", s):
        return None
    s = re.sub(r"[^\d,.\-]", "", s).replace(".", "").replace(",", "")
    try:
        return int(s)
    except ValueError:
        return None


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Kiểm tra kế hoạch tổ chức sự kiện CLB (Markdown).")
    ap.add_argument("plan", help="File kế hoạch .md")
    ap.add_argument("--max-load", type=float, help="Ngưỡng điểm tải/người (mặc định đọc trong kế hoạch)")
    ap.add_argument("--max-tasks", type=int, help="Ngưỡng số việc/người (tuỳ chọn)")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    text = Path(args.plan).read_text(encoding="utf-8")
    E, W = [], []

    for t in REQUIRED:
        if not re.search(rf"^#+[^\n]*{re.escape(t)}", text, re.M | re.I):
            E.append(f"Thiếu mục bắt buộc: {t}")
    left = re.findall(r"\{[^{}\n]{1,60}\}", text)
    if left:
        E.append(f"Còn {len(left)} chỗ trống của mẫu chưa điền, ví dụ: {left[0]}")
    m = re.search(r"Ngày sự kiện:?\**:?\s*\**\s*(\d{2}/\d{2}/\d{4})", text)
    event = pdate(m.group(1)) if m else None
    if not event or event == "invalid":
        E.append("Không đọc được 'Ngày sự kiện: dd/mm/yyyy'.")
        event = None

    # ---- 2. Cơ cấu ban
    bans = {}
    tb = tables(section(text, "Cơ cấu ban"))
    if not tb:
        E.append("Mục Cơ cấu ban không có bảng.")
    else:
        h, rows = tb[0]
        ib, il = col(h, "ban"), col(h, "truong ban", "truong")
        if ib is None or il is None:
            E.append("Bảng Cơ cấu ban cần cột Ban và Trưởng ban.")
        else:
            for r in rows:
                b, lead = cell(r, ib), cell(r, il)
                if not b:
                    continue
                bans[norm(b)] = lead
                if norm(lead) in EMPTY:
                    E.append(f"Ban '{b}' chưa có trưởng ban.")

    # ---- 3. Bảng phân công
    loads, counts = {}, {}
    tb = [t for t in tables(section(text, "Bảng phân công")) if col(t[0], "han") is not None]
    if not tb:
        E.append("Mục Bảng phân công không có bảng có cột Hạn chót.")
    else:
        h, rows = tb[0]
        iid, itask, iban = col(h, "ma"), col(h, "viec"), col(h, "ban")
        iown, idue, ist, imoc = col(h, "phu trach"), col(h, "han chot", "han"), col(h, "bat dau"), col(h, "moc")
        ipts = col(h, "diem")
        if iown is None:
            E.append("Bảng phân công thiếu cột Phụ trách (R).")
        if not rows:
            E.append("Bảng phân công không có việc nào.")
        for n, r in enumerate(rows, 1):
            name = cell(r, iid) or cell(r, itask) or f"dòng {n}"
            owner = cell(r, iown)
            if norm(owner) in EMPTY:
                E.append(f"{name}: chưa có người phụ trách.")
            else:
                for o in re.split(r"[,;/]| và ", owner):
                    o = o.strip()
                    if o:
                        counts[o] = counts.get(o, 0) + 1
                        try:
                            loads[o] = loads.get(o, 0) + float(cell(r, ipts) or 0)
                        except ValueError:
                            pass
            due = pdate(cell(r, idue))
            if due is None:
                E.append(f"{name}: thiếu hạn chót dạng dd/mm/yyyy.")
            elif due == "invalid":
                E.append(f"{name}: hạn chót '{cell(r, idue)}' không tồn tại.")
            elif event:
                after = norm(cell(r, imoc)).startswith("d+") or "sau su kien" in norm(cell(r, imoc))
                if due > event and not after:
                    E.append(f"{name}: hạn chót {due:%d/%m/%Y} sau ngày sự kiện nhưng không ghi mốc D+n.")
                if after and due <= event:
                    W.append(f"{name}: mốc ghi D+n nhưng hạn chót không sau ngày sự kiện.")
                if due > event + timedelta(days=30):
                    W.append(f"{name}: hạn chót quá xa sau sự kiện ({due:%d/%m/%Y}).")
            st = pdate(cell(r, ist)) if ist is not None else None
            if st == "invalid":
                E.append(f"{name}: ngày bắt đầu không tồn tại.")
            elif st and isinstance(due, type(st)) and st > due:
                E.append(f"{name}: ngày bắt đầu {st:%d/%m/%Y} sau hạn chót {due:%d/%m/%Y}.")
            b = cell(r, iban)
            if bans and b and norm(b) not in bans:
                E.append(f"{name}: ban '{b}' không có trong mục Cơ cấu ban.")
        if not any(loads.values()):
            loads = {}

    # ---- 4. Cân tải
    lm = re.search(r"Ngưỡng tải:?\**\s*(\d+(?:[.,]\d+)?)", text)
    max_load = args.max_load or (float(lm.group(1).replace(",", ".")) if lm else None)
    if loads and max_load:
        for p, v in loads.items():
            if v > max_load:
                E.append(f"{p} quá tải: {v:g} điểm > ngưỡng {max_load:g}.")
    elif not max_load and not args.max_tasks:
        W.append("Kế hoạch không ghi 'Ngưỡng tải: N' - không kiểm tra được quá tải theo điểm.")
    if counts:
        avg = sum(counts.values()) / len(counts)
        limit = args.max_tasks or max(round(avg * 2), 4)
        for p, c in counts.items():
            if c > limit:
                E.append(f"{p} nhận {c} việc, vượt ngưỡng {limit} việc/người.")
        if not loads and not args.max_tasks:
            W.append(f"Không có cột Điểm tải - kiểm tra theo số việc (ngưỡng {limit}).")

    # ---- 5. Kịch bản ngày D
    tb = [t for t in tables(section(text, "Kịch bản chương trình")) if col(t[0], "gio") is not None]
    if not tb:
        E.append("Mục Kịch bản chương trình không có bảng có cột Giờ.")
    else:
        h, rows = tb[0]
        ig, idur, iown = col(h, "gio"), col(h, "thoi luong"), col(h, "phu trach")
        prev, prev_end = None, None
        for n, r in enumerate(rows, 1):
            g = cell(r, ig)
            mm = re.match(r"(\d{1,2})[:hg](\d{2})", g)
            label = f"Kịch bản dòng {n} ({g})"
            if not mm:
                E.append(f"{label}: giờ không đúng dạng hh:mm.")
                continue
            t = int(mm.group(1)) * 60 + int(mm.group(2))
            if prev is not None and t < prev:
                E.append(f"{label}: giờ bắt đầu sớm hơn dòng trước.")
            if prev_end is not None and t != prev_end:
                W.append(f"{label}: dòng trước kết thúc lúc {prev_end // 60:02d}:{prev_end % 60:02d}, không khớp.")
            prev = t
            dm = re.search(r"(\d+)", cell(r, idur))
            prev_end = t + int(dm.group(1)) if dm else None
            if iown is not None and norm(cell(r, iown)) in EMPTY:
                E.append(f"{label}: chưa có người phụ trách.")
        if len(rows) < 5:
            W.append("Kịch bản ngày D ít hơn 5 hạng mục - kiểm tra lại độ chi tiết.")

    # ---- 6. Checklist
    items = re.findall(r"^\s*[-*] \[[ xX]\]", section(text, "Checklist hậu cần"), re.M)
    if len(items) < 10:
        E.append(f"Checklist hậu cần chỉ có {len(items)} mục dạng '- [ ]' (cần ít nhất 10).")

    # ---- 7. Ngân sách
    tb = [t for t in tables(section(text, "Ngân sách")) if col(t[0], "thanh tien") is not None]
    if not tb:
        E.append("Mục Ngân sách không có bảng có cột Thành tiền.")
    else:
        h, rows = tb[0]
        iname, iq, ip, iamt = col(h, "hang muc", "khoan"), col(h, "so luong"), col(h, "don gia"), col(h, "thanh tien")
        total_row, s, has_reserve = None, 0, False
        for r in rows:
            nm = norm(cell(r, iname)) or norm(" ".join(r))
            amt = money(cell(r, iamt))
            if "tong" in nm:
                total_row = amt
                continue
            if "du phong" in nm:
                has_reserve = True
            if amt is None:
                continue
            s += amt
            q, p = money(cell(r, iq)), money(cell(r, ip))
            if q is not None and p is not None and q * p != amt:
                E.append(f"Ngân sách '{cell(r, iname)}': {q} x {p:,} = {q * p:,} khác thành tiền {amt:,}.")
        if not has_reserve:
            E.append("Ngân sách thiếu dòng Dự phòng (khuyến nghị 10% tổng chi).")
        if total_row is None:
            E.append("Ngân sách thiếu dòng Tổng cộng.")
        elif total_row != s:
            E.append(f"Ngân sách: tổng các dòng {s:,} khác dòng Tổng cộng {total_row:,}.")

    # ---- 8. Rủi ro
    tb = tables(section(text, "Rủi ro"))
    if not tb:
        E.append("Mục Rủi ro không có bảng.")
    else:
        h, rows = tb[0]
        ilvl, iplan, iown, irisk = col(h, "muc do"), col(h, "xu ly", "ung pho"), col(h, "nguoi"), col(h, "rui ro")
        if ilvl is None or iplan is None or iown is None:
            E.append("Bảng rủi ro cần cột Mức độ, Phương án xử lý, Người xử lý.")
        else:
            for r in rows:
                nm = cell(r, irisk) or r[0]
                if norm(cell(r, ilvl)) not in ("cao", "trung binh", "thap"):
                    E.append(f"Rủi ro '{nm}': mức độ phải là Cao / Trung bình / Thấp.")
                if norm(cell(r, iplan)) in EMPTY:
                    E.append(f"Rủi ro '{nm}': thiếu phương án xử lý.")
                if norm(cell(r, iown)) in EMPTY:
                    E.append(f"Rủi ro '{nm}': thiếu người xử lý.")
        if len(rows) < 5:
            E.append(f"Kế hoạch rủi ro chỉ có {len(rows)} rủi ro (cần ít nhất 5).")

    # ---- 9. Lịch họp
    tb = tables(section(text, "Lịch họp"))
    if not tb:
        E.append("Mục Lịch họp không có bảng.")
    else:
        h, rows = tb[0]
        idate = col(h, "ngay")
        before = 0
        for r in rows:
            d = pdate(cell(r, idate))
            if d == "invalid" or d is None:
                E.append(f"Lịch họp '{r[0]}': ngày không hợp lệ.")
            elif event and d < event:
                before += 1
        if event and not before:
            E.append("Lịch họp không có buổi nào trước ngày sự kiện.")

    for w in W:
        print("CẢNH BÁO:", w)
    if E:
        for e in E:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(E)} lỗi, {len(W)} cảnh báo)")
        sys.exit(1)
    print(f"Kết quả: ĐẠT ({len(W)} cảnh báo)")


if __name__ == "__main__":
    main()
