#!/usr/bin/env python3
"""Tính KPI và tỷ lệ đạt SLA từ nhật ký ticket khiếu nại (CSV), kèm bảng Pareto nguyên nhân.

Dùng cho bước rà soát định kỳ: đo xem quy trình có được làm đúng không và lỗi nào chiếm nhiều nhất.

File CSV (UTF-8, dòng đầu là tiêu đề) cần các cột:
    ma_ticket, muc, tiep_nhan, phan_hoi_dau, giai_quyet
và có thể có thêm:
    kenh, nhom_nguyen_nhan, san_pham, mo_lai (0/1), leo_thang (0/1),
    so_nguoi_xu_ly (số), csat (1-5)
Thời điểm ghi dạng dd/mm/yyyy HH:MM. Ô giai_quyet để trống = ticket chưa xong.

SLA lấy theo thứ tự ưu tiên:
1. --quy-trinh: đọc bảng "Phân loại mức độ và SLA" trong file quy trình markdown.
   Thời gian có chữ "làm việc" tính theo giờ làm việc; còn lại tính theo giờ lịch.
2. Mặc định: P1 30 phút / 24 giờ (giờ lịch); P2 2 giờ / 2 ngày làm việc;
   P3 4 giờ / 3 ngày làm việc; P4 8 giờ / 5 ngày làm việc (giờ làm việc).

Cách dùng:
    python sla_report.py nhat_ky.csv [--quy-trinh quy_trinh.md] [-o bao_cao.md]
        [--gio-lam-viec 08:00-17:30] [--ngay-lam-viec 2-7] [--ngay-nghi 01/01/2027,02/01/2027]
        [--ngay-bao-cao "31/12/2026 17:30"]
Thoát với mã 0 nếu tính được, 1 nếu dữ liệu lỗi (in danh sách dòng lỗi).
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

FMT = "%d/%m/%Y %H:%M"
DEFAULT_SLA = {
    "P1": ((0.5, False), (24, False)),
    "P2": ((2, True), ("2d", True)),
    "P3": ((4, True), ("3d", True)),
    "P4": ((8, True), ("5d", True)),
}


class WorkCalendar:
    def __init__(self, hours, days, holidays):
        a, b = hours.split("-")
        self.start = datetime.strptime(a.strip(), "%H:%M").time()
        self.end = datetime.strptime(b.strip(), "%H:%M").time()
        self.day_len = (datetime.combine(datetime.min, self.end) - datetime.combine(datetime.min, self.start)).seconds / 3600
        lo, hi = days.split("-")
        # 2 = thứ Hai ... 7 = thứ Bảy, 8 = Chủ nhật  ->  weekday() 0..6
        self.days = {d - 2 for d in range(int(lo), int(hi) + 1)}
        self.holidays = holidays

    def business_hours(self, t0, t1):
        if t1 <= t0:
            return 0.0
        total, day = 0.0, t0.date()
        while day <= t1.date():
            if day.weekday() in self.days and day not in self.holidays:
                ws, we = datetime.combine(day, self.start), datetime.combine(day, self.end)
                a, b = max(ws, t0), min(we, t1)
                if b > a:
                    total += (b - a).total_seconds() / 3600
            day += timedelta(days=1)
        return total


def parse_duration(text):
    """Trả về (giá trị, đơn vị là ngày làm việc?, tính giờ làm việc?)."""
    t = text.lower().replace(",", ".")
    m = re.search(r"(\d+(?:\.\d+)?)\s*(phút|giờ|tiếng|ngày|tuần)", t)
    if not m:
        return None
    num, unit = float(m.group(1)), m.group(2)
    business = "làm việc" in t[m.start(): m.end() + 12]
    if unit == "phút":
        return (num / 60, business)
    if unit in ("giờ", "tiếng"):
        return (num, business)
    if unit == "tuần":
        return (f"{num * (6 if business else 7)}d", business)
    return (f"{num}d", business)


def sla_from_process(path):
    text = Path(path).read_text(encoding="utf-8")
    m = re.search(r"^#+[^\n]*Phân loại mức độ[^\n]*\n(.*?)(?=^#{1,2}\s|\Z)", text, re.M | re.S)
    if not m:
        return None
    rows = [l.strip() for l in m.group(1).splitlines() if l.strip().startswith("|")]
    if len(rows) < 3:
        return None
    header = [c.strip().lower() for c in rows[0].strip("|").split("|")]
    i_fr = next((i for i, h in enumerate(header) if "phản hồi đầu" in h), None)
    i_res = next((i for i, h in enumerate(header) if "giải quyết" in h), None)
    if i_fr is None or i_res is None:
        return None
    out = {}
    for r in rows[2:]:
        cells = [c.strip() for c in r.strip("|").split("|")]
        lv = re.match(r"\s*(P\d)", cells[0], re.I)
        fr, res = parse_duration(cells[i_fr]), parse_duration(cells[i_res])
        if lv and fr and res:
            out[lv.group(1).upper()] = (fr, res)
    return out or None


def to_hours(spec, cal):
    value, business = spec
    if isinstance(value, str) and value.endswith("d"):
        n = float(value[:-1])
        return (n * cal.day_len if business else n * 24), business
    return float(value), business


def elapsed(t0, t1, business, cal):
    return cal.business_hours(t0, t1) if business else (t1 - t0).total_seconds() / 3600


def pct(a, b):
    return f"{a / b * 100:.0f}%" if b else "Không có dữ liệu"


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Báo cáo KPI, tỷ lệ đạt SLA và Pareto nguyên nhân từ nhật ký ticket khiếu nại (CSV).")
    ap.add_argument("csv", help="File nhật ký ticket (CSV UTF-8)")
    ap.add_argument("--quy-trinh", help="File quy trình markdown để đọc SLA theo mức")
    ap.add_argument("-o", "--output", help="Ghi báo cáo ra file markdown")
    ap.add_argument("--gio-lam-viec", default="08:00-17:30", help="Khung giờ làm việc, mặc định 08:00-17:30")
    ap.add_argument("--ngay-lam-viec", default="2-7", help="Thứ làm việc, 2=thứ Hai ... 8=Chủ nhật; mặc định 2-7")
    ap.add_argument("--ngay-nghi", default="", help="Danh sách ngày nghỉ lễ dd/mm/yyyy, cách nhau dấu phẩy")
    ap.add_argument("--ngay-bao-cao", help="Thời điểm chốt số liệu dd/mm/yyyy HH:MM (mặc định: bây giờ)")
    args = ap.parse_args()

    holidays = {datetime.strptime(d.strip(), "%d/%m/%Y").date() for d in args.ngay_nghi.split(",") if d.strip()}
    cal = WorkCalendar(args.gio_lam_viec, args.ngay_lam_viec, holidays)
    now = datetime.strptime(args.ngay_bao_cao, FMT) if args.ngay_bao_cao else datetime.now()
    sla = DEFAULT_SLA
    source = "mặc định của script"
    if args.quy_trinh:
        parsed = sla_from_process(args.quy_trinh)
        if parsed:
            sla, source = parsed, f"bảng mức độ trong {Path(args.quy_trinh).name}"
        else:
            print("CẢNH BÁO: không đọc được bảng SLA trong file quy trình, dùng SLA mặc định.")

    errors, tickets = [], []
    with open(args.csv, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        need = {"ma_ticket", "muc", "tiep_nhan", "phan_hoi_dau", "giai_quyet"}
        if not need.issubset(set(reader.fieldnames or [])):
            print("LỖI: CSV thiếu cột bắt buộc:", ", ".join(sorted(need - set(reader.fieldnames or []))))
            sys.exit(1)
        for n, row in enumerate(reader, 2):
            try:
                lv = row["muc"].strip().upper()[:2]
                if lv not in sla:
                    raise ValueError(f"mức '{row['muc']}' không có trong SLA")
                t0 = datetime.strptime(row["tiep_nhan"].strip(), FMT)
                t1 = datetime.strptime(row["phan_hoi_dau"].strip(), FMT) if row["phan_hoi_dau"].strip() else None
                t2 = datetime.strptime(row["giai_quyet"].strip(), FMT) if row["giai_quyet"].strip() else None
                if (t1 and t1 < t0) or (t2 and t2 < t0):
                    raise ValueError("thời điểm phản hồi/giải quyết sớm hơn tiếp nhận")
            except ValueError as e:
                msg = str(e)
                if "does not match format" in msg or "unconverted data" in msg or "out of range" in msg:
                    msg = "thời điểm sai hoặc không tồn tại (cần dạng dd/mm/yyyy HH:MM)"
                errors.append(f"Dòng {n} ({row.get('ma_ticket', '')}): {msg}")
                continue
            tickets.append((row, lv, t0, t1, t2))
    if errors:
        for e in errors:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} dòng lỗi) - sửa nhật ký rồi chạy lại.")
        sys.exit(1)
    if not tickets:
        print("LỖI: nhật ký không có ticket nào.")
        sys.exit(1)

    per = defaultdict(lambda: Counter())
    frt = defaultdict(list)
    breaches = []
    for row, lv, t0, t1, t2 in tickets:
        (fr_h, fr_b), (res_h, res_b) = to_hours(sla[lv][0], cal), to_hours(sla[lv][1], cal)
        c = per[lv]
        c["tong"] += 1
        e1 = elapsed(t0, t1 or now, fr_b, cal)
        frt[lv].append(e1)
        if e1 <= fr_h:
            c["fr_dat"] += 1
        else:
            breaches.append((row["ma_ticket"], lv, "Phản hồi đầu", f"{e1:.1f} / {fr_h:g} giờ{' làm việc' if fr_b else ''}"))
        e2 = elapsed(t0, t2 or now, res_b, cal)
        if t2:
            c["da_xong"] += 1
            if e2 <= res_h:
                c["res_dat"] += 1
        if e2 > res_h:
            state = "Giải quyết" if t2 else "Giải quyết (đang mở, đã quá hạn)"
            breaches.append((row["ma_ticket"], lv, state, f"{e2:.1f} / {res_h:g} giờ{' làm việc' if res_b else ''}"))
        if not t2:
            c["dang_mo"] += 1

    lines = [f"# Báo cáo SLA và KPI khiếu nại", "",
             f"- Nhật ký: {Path(args.csv).name}; số ticket: {len(tickets)}; chốt số liệu: {now.strftime(FMT)}",
             f"- SLA theo: {source}; giờ làm việc {args.gio_lam_viec}, thứ {args.ngay_lam_viec}", "",
             "## Tỷ lệ đạt SLA theo mức", "",
             "| Mức | Số ticket | Phản hồi đầu đúng hạn | Phản hồi đầu trung bình (giờ) | Đã xong | Giải quyết đúng hạn (trên số đã xong) | Đang mở |",
             "|---|---|---|---|---|---|---|"]
    tot = Counter()
    for lv in sorted(per):
        c = per[lv]
        tot.update(c)
        avg = sum(frt[lv]) / len(frt[lv])
        lines.append(f"| {lv} | {c['tong']} | {pct(c['fr_dat'], c['tong'])} | {avg:.1f} | {c['da_xong']} | {pct(c['res_dat'], c['da_xong'])} | {c['dang_mo']} |")
    lines.append(f"| Tổng | {tot['tong']} | {pct(tot['fr_dat'], tot['tong'])} | - | {tot['da_xong']} | {pct(tot['res_dat'], tot['da_xong'])} | {tot['dang_mo']} |")

    closed = [t for t in tickets if t[4]]
    kpi = ["", "## KPI khác", "", "| Chỉ số | Giá trị | Cách tính |", "|---|---|---|"]
    rows = [t[0] for t in tickets]
    if rows and "so_nguoi_xu_ly" in rows[0]:
        fcr = sum(1 for t in closed if t[0].get("so_nguoi_xu_ly", "").strip() == "1")
        kpi.append(f"| Giải quyết ngay lần đầu (FCR) | {pct(fcr, len(closed))} | Ticket đã xong chỉ 1 người xử lý / ticket đã xong |")
    if rows and "csat" in rows[0]:
        scores = [int(r["csat"]) for r in rows if r.get("csat", "").strip().isdigit()]
        good = sum(1 for s in scores if s >= 4)
        kpi.append(f"| Hài lòng (CSAT) | {pct(good, len(scores))} ({len(scores)} phiếu) | Phiếu 4-5 sao / phiếu trả lời |")
        kpi.append(f"| Tỷ lệ phản hồi khảo sát | {pct(len(scores), len(closed))} | Phiếu trả lời / ticket đã xong |")
    if rows and "mo_lai" in rows[0]:
        kpi.append(f"| Tỷ lệ mở lại | {pct(sum(1 for t in closed if t[0].get('mo_lai', '').strip() == '1'), len(closed))} | Ticket mở lại / ticket đã xong |")
    if rows and "leo_thang" in rows[0]:
        kpi.append(f"| Tỷ lệ leo thang | {pct(sum(1 for r in rows if r.get('leo_thang', '').strip() == '1'), len(rows))} | Ticket leo thang / tổng ticket |")
    lines += kpi

    for key, title in (("nhom_nguyen_nhan", "Pareto nhóm nguyên nhân"), ("san_pham", "Pareto sản phẩm"), ("kenh", "Phân bố theo kênh")):
        if rows and key in rows[0]:
            cnt = Counter(r[key].strip() or "Chưa ghi" for r in rows)
            lines += ["", f"## {title}", "", "| Nhóm | Số ticket | Tỷ lệ | Cộng dồn |", "|---|---|---|---|"]
            cum = 0
            for k, v in cnt.most_common():
                cum += v
                lines.append(f"| {k} | {v} | {v / len(rows) * 100:.0f}% | {cum / len(rows) * 100:.0f}% |")
            if key == "nhom_nguyen_nhan":
                top = [k for k, v in cnt.most_common()]
                cut = []
                cum = 0
                for k in top:
                    cut.append(k)
                    cum += cnt[k]
                    if cum / len(rows) >= 0.8:
                        break
                lines.append(f"\nNhóm chiếm khoảng 80% khiếu nại (ưu tiên phân tích 5 Whys): {', '.join(cut)}.")

    lines += ["", "## Ticket vi phạm SLA", ""]
    if breaches:
        lines += ["| Mã ticket | Mức | Loại vi phạm | Thực tế / SLA |", "|---|---|---|---|"]
        lines += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in breaches]
    else:
        lines.append("Không có")
    report = "\n".join(lines) + "\n"
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"Đã ghi báo cáo: {args.output}")
    print(report)


if __name__ == "__main__":
    main()
