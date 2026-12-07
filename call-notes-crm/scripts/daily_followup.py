#!/usr/bin/env python3
"""Tổng hợp cuối ngày: từ các ghi chú cuộc gọi (markdown theo mẫu) lập danh sách việc ngày mai
xếp theo ưu tiên, kèm thống kê ngày và các thông tin còn thiếu hay gặp.

Quy tắc ưu tiên cho mỗi việc (bước tiếp theo):
  P1 - Làm đầu tiên : hạn đã qua / hạn hôm nay mà chưa xác nhận xong; hoặc hạn ngày mai với khách Nóng
  P2 - Trong ngày   : hạn ngày mai với khách Ấm
  P3 - Khi rảnh     : hạn ngày mai với khách Lạnh
  Chuẩn bị (P2)     : việc của khách Nóng có hạn trong 2 ngày làm việc sau ngày mai (demo, báo giá...)
  Các việc có hạn sau ngày mai đưa vào "Lịch các ngày tiếp theo".
Trong cùng mức: khách Nóng trước, rồi hạn sớm hơn, rồi ngân sách lớn hơn.
"Ngày mai" = ngày làm việc kế tiếp (bỏ Chủ nhật; thêm --nghi-thu-bay nếu nghỉ thứ Bảy).

Cách dùng:
    python daily_followup.py ghi_chu.md [ghi_chu_2.md ...] [--ngay 07/12/2026] [--nghi-thu-bay]
                             [--da-xong "Gửi tài liệu*"] [-o bao_cao_cuoi_ngay.md]
--da-xong: các việc hạn hôm nay đã làm xong (khớp phần đầu tên việc, dùng nhiều lần được);
           việc hạn hôm nay không khai báo đã xong sẽ được đưa lên P1 để kiểm tra.
Mã thoát: 0 = đã lập báo cáo, 1 = ghi chú có lỗi định dạng (chạy check_call_notes.py để xem).
"""
import argparse
import re
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_call_notes as ccn  # noqa: E402
from notes_to_crm import parse_money  # noqa: E402

LEVEL_RANK = {"Nóng": 0, "Ấm": 1, "Lạnh": 2}


def next_workday(d, skip_sat):
    d += timedelta(days=1)
    while d.weekday() == 6 or (skip_sat and d.weekday() == 5):
        d += timedelta(days=1)
    return d


def fmt_money(v):
    return f"{int(v):,}".replace(",", ".") + " VNĐ" if v else "Chưa rõ"


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--ngay", help="Ngày báo cáo dd/mm/yyyy (mặc định: ngày gọi xuất hiện nhiều nhất)")
    ap.add_argument("--nghi-thu-bay", action="store_true", help="Không làm thứ Bảy")
    ap.add_argument("--da-xong", action="append", default=[], help="Tên (phần đầu) việc hạn hôm nay đã xong")
    ap.add_argument("-o", "--output", help="Ghi báo cáo ra file markdown (mặc định in ra màn hình)")
    args = ap.parse_args()

    calls = []
    for fp in args.files:
        calls += ccn.parse_notes(Path(fp).read_text(encoding="utf-8-sig"))
    if not calls:
        print("LỖI: không thấy cuộc gọi nào.")
        sys.exit(1)
    bad = 0
    for c in calls:
        errors, _ = ccn.check_call(c)
        bad += len(errors)
    if bad:
        print(f"LỖI: ghi chú còn {bad} lỗi định dạng - chạy check_call_notes.py và sửa trước khi tổng hợp.")
        sys.exit(1)

    dates = [ccn.call_datetime(c).date() for c in calls if ccn.call_datetime(c)]
    today = datetime.strptime(args.ngay, "%d/%m/%Y").date() if args.ngay else Counter(dates).most_common(1)[0][0]
    tomorrow = next_workday(datetime.combine(today, datetime.min.time()), args.nghi_thu_bay).date()
    sales = Counter(c["fields"].get("Sales phụ trách", "") for c in calls).most_common(1)[0][0]
    done = [d.lower() for d in args.da_xong]

    tasks = []
    for c in calls:
        lvl = c.get("level") or "Lạnh"
        money = parse_money(c["fields"].get("Ngân sách", ""))[0]
        company = re.sub(r"\s+-\s+.*$", "", c["fields"].get("Công ty", c["title"]))
        for s in c["steps"]:
            d = s["date"].date()
            is_done = d <= today and any(s["viec"].lower().startswith(x) for x in done)
            tasks.append({"call": c, "lvl": lvl, "money": int(money) if money else 0, "company": company,
                          "viec": s["viec"], "date": d, "nguoi": s["nguoi"], "done": is_done})

    prep_until = next_workday(datetime.combine(next_workday(datetime.combine(tomorrow, datetime.min.time()),
                              args.nghi_thu_bay), datetime.min.time()), args.nghi_thu_bay).date()

    def prio(t):
        if t["date"] <= today:
            return "P1"
        if t["date"] == tomorrow:
            return {"Nóng": "P1", "Ấm": "P2", "Lạnh": "P3"}[t["lvl"]]
        if t["lvl"] == "Nóng" and t["date"] <= prep_until:
            return "P2"
        return None

    def reason(t):
        r = [f"khách {t['lvl']}"]
        if t["date"] < today:
            r.append("đã quá hạn")
        elif t["date"] == today:
            r.append("hạn hôm nay, chưa xác nhận xong")
        elif t["date"] == tomorrow:
            r.append("hạn ngày mai")
        else:
            r.append(f"hạn {t['date'].strftime('%d/%m/%Y')} - chuẩn bị từ ngày mai")
        if t["money"]:
            r.append(f"ngân sách {fmt_money(t['money'])}")
        return ", ".join(r)

    open_tasks = [t for t in tasks if not t["done"]]
    tm = sorted([t for t in open_tasks if prio(t)],
                key=lambda t: (prio(t), LEVEL_RANK[t["lvl"]], t["date"], -t["money"]))
    later = sorted([t for t in open_tasks if not prio(t)], key=lambda t: (t["date"], LEVEL_RANK[t["lvl"]]))
    others = [t for t in open_tasks if sales and sales.lower() not in t["nguoi"].lower()]
    lv = Counter(c.get("level") for c in calls)
    hot_money = sum(int(parse_money(c["fields"].get("Ngân sách", ""))[0] or 0) for c in calls if c.get("level") == "Nóng")
    miss = Counter(f for c in calls for f in ccn.DISCOVERY + ["Điện thoại / Email", "Nguồn khách"]
                   if ccn.is_missing(c["fields"].get(f)))

    L = [f"# Báo cáo cuối ngày {today.strftime('%d/%m/%Y')} - {sales}", "",
         "## 1. Tổng quan ngày", "",
         f"- **Số cuộc gọi đã ghi:** {len(calls)} (Nóng {lv.get('Nóng', 0)} - Ấm {lv.get('Ấm', 0)} - Lạnh {lv.get('Lạnh', 0)})",
         f"- **Ngân sách khách Nóng (ước tính):** {fmt_money(hot_money)}",
         f"- **Việc cho ngày {tomorrow.strftime('%d/%m/%Y')}:** {len(tm)} việc "
         f"(P1: {sum(1 for t in tm if prio(t) == 'P1')}, P2: {sum(1 for t in tm if prio(t) == 'P2')}, "
         f"P3: {sum(1 for t in tm if prio(t) == 'P3')})", "",
         f"## 2. Việc ngày mai {tomorrow.strftime('%d/%m/%Y')} (xếp theo ưu tiên)", ""]
    if tm:
        L += ["| # | Ưu tiên | Khách | Việc | Hạn | Người làm | Lý do ưu tiên |", "|---|---|---|---|---|---|---|"]
        for i, t in enumerate(tm, 1):
            L.append(f"| {i} | {prio(t)} | {t['company']} | {t['viec']} | {t['date'].strftime('%d/%m/%Y')} | {t['nguoi']} | {reason(t)} |")
    else:
        L.append("Không có")
    L += ["", "## 3. Lịch các ngày tiếp theo", ""]
    if later:
        L += ["| Hạn | Khách | Mức | Việc | Người làm |", "|---|---|---|---|---|"]
        for t in later:
            L.append(f"| {t['date'].strftime('%d/%m/%Y')} | {t['company']} | {t['lvl']} | {t['viec']} | {t['nguoi']} |")
    else:
        L.append("Không có")
    L += ["", "## 4. Việc cần người khác làm / cần giao", ""]
    if others:
        L += ["| Khách | Việc | Hạn | Người làm | Cần làm |", "|---|---|---|---|---|"]
        for t in others:
            ask = "Giao việc và chốt người làm" if t["nguoi"].lower().startswith("chưa rõ") else "Nhắn nhờ và xác nhận đã nhận việc"
            L.append(f"| {t['company']} | {t['viec']} | {t['date'].strftime('%d/%m/%Y')} | {t['nguoi']} | {ask} |")
    else:
        L.append("Không có")
    L += ["", "## 5. Khách Nóng cần theo sát", ""]
    hot = [c for c in calls if c.get("level") == "Nóng"]
    for c in hot:
        name = re.sub(r"\s+-\s+.*$", "", c["fields"].get("Công ty", c["title"]))
        L.append(f"- **{name}:** {c['fields'].get('Tóm tắt 1 câu', '')}")
    if not hot:
        L.append("Không có")
    L += ["", "## 6. Thông tin còn thiếu hay gặp", ""]
    if miss:
        L += ["| Trường chưa hỏi | Số cuộc gọi | Gợi ý |", "|---|---|---|"]
        for f, n in miss.most_common():
            L.append(f"| {f} | {n}/{len(calls)} | Đưa câu hỏi về {f.lower()} vào kịch bản gọi |")
    else:
        L.append("Không có")
    L += ["", "## 7. Cần xác nhận", ""]
    conf = [(c["title"], c["fields"].get("Cần xác nhận", "")) for c in calls
            if not c["fields"].get("Cần xác nhận", "").lower().startswith("không có")]
    L += [f"- **{t}:** {v}" for t, v in conf] or ["Không có"]
    text = "\n".join(L) + "\n"
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(text, encoding="utf-8")
        print(f"Đã lập báo cáo: {args.output} ({len(tm)} việc ngày mai, {len(later)} việc các ngày sau)")
    else:
        print(text)
    sys.exit(0)


if __name__ == "__main__":
    main()
