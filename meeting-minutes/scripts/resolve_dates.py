#!/usr/bin/env python3
"""Quy đổi mốc thời gian tương đối tiếng Việt thành ngày cụ thể (dd/mm/yyyy) dựa trên ngày họp.

Hai cách dùng:
1) Quy đổi từng cụm từ:
    python resolve_dates.py --ngay-hop 03/12/2026 "thứ Sáu tuần sau" "cuối tháng" "3 ngày nữa"
2) Quét cả bản ghi, liệt kê mọi cụm thời gian tìm thấy và ngày quy đổi:
    python resolve_dates.py --ngay-hop 03/12/2026 --scan transcript_sach.txt

Quy ước (giống references/quy-tac-trich-xuat.md):
- Tuần bắt đầu từ thứ Hai. "thứ X tuần này" đã qua so với ngày họp -> hiểu là tuần sau (có ghi chú).
- "cuối tuần" = thứ Sáu (ghi chú cần xác nhận nếu ý là thứ Bảy/Chủ nhật).
- "đầu tháng sau" = ngày 05 tháng sau (ước tính, cần xác nhận). "giữa tháng" = ngày 15.
- "cuối quý" = ngày cuối của quý chứa ngày họp. "cuối năm" = 31/12.
- Cụm không quy đổi được chắc chắn ("sớm nhất có thể", "khi nào xong") -> "Chưa xác định".
"""
import argparse
import calendar
import re
import sys
from datetime import date, timedelta

WEEKDAYS = {
    "hai": 0, "2": 0, "ba": 1, "3": 1, "tư": 2, "tu": 2, "4": 2, "năm": 3, "nam": 3, "5": 3,
    "sáu": 4, "sau": 4, "6": 4, "bảy": 5, "bay": 5, "7": 5,
}
NUM_WORDS = {"một": 1, "hai": 2, "ba": 3, "bốn": 4, "năm": 5, "sáu": 6, "bảy": 7, "tám": 8, "chín": 9, "mười": 10, "mươi": 10}
VAGUE = ["càng sớm càng tốt", "sớm nhất có thể", "khi nào xong", "khi nào rảnh", "sớm sớm", "asap", "khi có thể"]


def fmt(d: date) -> str:
    return d.strftime("%d/%m/%Y")


def end_of_month(d: date) -> date:
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])


def add_months(d: date, n: int, day: int) -> date:
    m = d.month - 1 + n
    y, m = d.year + m // 12, m % 12 + 1
    return date(y, m, min(day, calendar.monthrange(y, m)[1]))


def to_int(tok: str) -> int:
    tok = tok.lower()
    return int(tok) if tok.isdigit() else NUM_WORDS.get(tok, 0)


def resolve(phrase: str, base: date):
    """Trả về (ngày | None, ghi chú)."""
    p = " ".join(phrase.lower().split())
    monday = base - timedelta(days=base.weekday())

    for v in VAGUE:
        if v in p:
            return None, "Không có hạn cụ thể -> Chưa xác định"

    m = re.search(r"(?:ngày\s+)?(\d{1,2})[/.-](\d{1,2})(?:[/.-](\d{2,4}))?", p)
    if m:
        dd, mm = int(m.group(1)), int(m.group(2))
        yy = m.group(3)
        if yy:
            y = int(yy) + (2000 if len(yy) == 2 else 0)
            note = ""
        else:
            y = base.year
            note = "Năm suy ra theo ngày họp"
            try:
                if date(y, mm, dd) < base:
                    y += 1
                    note = "Ngày/tháng đã qua trong năm -> hiểu là năm sau, cần xác nhận"
            except ValueError:
                pass
        try:
            return date(y, mm, dd), note
        except ValueError:
            return None, "Ngày không hợp lệ"

    if re.search(r"\bhôm nay\b|\btrong ngày\b|\bchiều nay\b|\bsáng nay\b|\btối nay\b", p):
        return base, ""
    if re.search(r"\bngày kia\b|\bngày mốt\b|\bmốt\b", p):
        return base + timedelta(days=2), ""
    if re.search(r"\b(ngày )?mai\b", p):
        return base + timedelta(days=1), ""

    m = re.search(r"(?:thứ\s*(hai|ba|tư|tu|năm|nam|sáu|sau|bảy|bay|[2-7])|(chủ nhật|cn))(?:\s+(tuần này|tuần sau|tuần tới|tuần kế tiếp|tuần nữa))?", p)
    if m:
        wd = 6 if m.group(2) else WEEKDAYS[m.group(1)]
        which = m.group(3) or ""
        if which in ("tuần sau", "tuần tới", "tuần kế tiếp", "tuần nữa"):
            return monday + timedelta(days=7 + wd), ""
        d = monday + timedelta(days=wd)
        if d < base:
            return d + timedelta(days=7), "Thứ này của tuần hiện tại đã qua -> hiểu là tuần sau, cần xác nhận"
        if d == base and not which:
            return d + timedelta(days=7), "Trùng ngày họp -> hiểu là tuần sau, cần xác nhận"
        return d, ""

    # Khoảng thời gian: "trong 3 ngày", "sau 2 tuần", "3 ngày nữa", "2 tuần tới"
    num = r"(\d+|một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)"
    m = re.search(rf"\b(?:trong|sau)\s+{num}\s+(ngày|tuần|tháng)\b", p) or \
        re.search(rf"\b{num}\s+(ngày|tuần|tháng)\s+(?:nữa|tới)\b", p)
    if m:
        n = to_int(m.group(1))
        unit = m.group(2)
        if unit == "ngày":
            return base + timedelta(days=n), ""
        if unit == "tuần":
            return base + timedelta(weeks=n), ""
        return add_months(base, n, base.day), ""

    if "cuối tuần" in p:
        offset = 7 if re.search(r"cuối tuần (sau|tới)", p) else 0
        d = monday + timedelta(days=4 + offset)
        if d < base:
            d += timedelta(days=7)
        return d, "Hiểu 'cuối tuần' là thứ Sáu; nếu ý là thứ Bảy/Chủ nhật cần xác nhận"
    if "đầu tuần sau" in p or "đầu tuần tới" in p:
        return monday + timedelta(days=7), "Hiểu là thứ Hai tuần sau"
    if "cuối tháng" in p:
        if re.search(r"cuối tháng (sau|tới)", p):
            return end_of_month(add_months(base, 1, 1)), ""
        return end_of_month(base), ""
    if re.search(r"đầu tháng (sau|tới)", p):
        return add_months(base, 1, 5), "Ước tính ngày 05 tháng sau, cần xác nhận"
    if re.search(r"giữa tháng (sau|tới)", p):
        return add_months(base, 1, 15), "Ước tính ngày 15 tháng sau, cần xác nhận"
    if "giữa tháng" in p:
        d = base.replace(day=15)
        return (d if d >= base else add_months(base, 1, 15)), "Ước tính ngày 15, cần xác nhận"
    if "cuối quý" in p:
        q_end_month = ((base.month - 1) // 3 + 1) * 3
        return end_of_month(date(base.year, q_end_month, 1)), ""
    if "cuối năm" in p:
        return date(base.year, 12, 31), ""
    if "tuần sau" in p or "tuần tới" in p:
        return monday + timedelta(days=11), "Chỉ nói 'tuần sau' -> lấy thứ Sáu tuần sau, cần xác nhận"
    if "tháng sau" in p or "tháng tới" in p:
        return end_of_month(add_months(base, 1, 1)), "Chỉ nói 'tháng sau' -> lấy cuối tháng sau, cần xác nhận"
    return None, "Không nhận ra mốc thời gian -> Chưa xác định"


SCAN_RE = re.compile(
    r"(hôm nay|chiều nay|sáng nay|tối nay|ngày mai|\bmai\b|ngày kia|ngày mốt|"
    r"(?:trong|sau)\s+(?:\d+|một|hai|ba|bốn|năm|sáu|bảy|mười)\s+(?:ngày|tuần|tháng)|"
    r"(?:\d+|một|hai|ba|bốn|năm|sáu|bảy|mười)\s+(?:ngày|tuần|tháng)\s+nữa|"
    r"thứ\s*(?:hai|ba|tư|năm|sáu|bảy|[2-7])(?:\s+tuần\s+(?:này|sau|tới))?|chủ nhật(?:\s+tuần\s+(?:này|sau|tới))?|"
    r"đầu tuần (?:sau|tới)|cuối tuần(?:\s+(?:này|sau|tới))?|cuối tháng(?:\s+(?:này|sau|tới))?|đầu tháng (?:sau|tới)|"
    r"giữa tháng(?:\s+(?:sau|tới))?|cuối quý|cuối năm|tuần (?:sau|tới)|tháng (?:sau|tới)|"
    r"(?:ngày\s+)?\d{1,2}/\d{1,2}(?:/\d{2,4})?|càng sớm càng tốt|sớm nhất có thể|khi nào xong)",
    re.I,
)


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ngay-hop", required=True, help="Ngày họp dd/mm/yyyy")
    ap.add_argument("--scan", help="File bản ghi cần quét các cụm thời gian")
    ap.add_argument("phrases", nargs="*")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        base = date(*reversed([int(x) for x in re.split(r"[/.-]", args.ngay_hop)]))
    except Exception:
        sys.exit("Ngày họp phải có dạng dd/mm/yyyy")
    thu = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]
    print(f"Ngày họp: {fmt(base)} ({thu[base.weekday()]})\n")

    items = []
    if args.scan:
        with open(args.scan, encoding="utf-8-sig") as f:
            for ln, line in enumerate(f, 1):
                for m in SCAN_RE.finditer(line):
                    ctx = line.strip()
                    s = max(0, m.start() - 40)
                    items.append((m.group(0), f"dòng {ln}: ...{line[s:m.end() + 30].strip()}..."))
    items += [(p, "") for p in args.phrases]
    if not items:
        sys.exit("Không có cụm nào để quy đổi.")

    print("| Cụm gốc | Ngày quy đổi | Thứ | Ghi chú | Vị trí |")
    print("|---|---|---|---|---|")
    for phrase, where in items:
        d, note = resolve(phrase, base)
        print(f"| {phrase} | {fmt(d) if d else 'Chưa xác định'} | {thu[d.weekday()] if d else '-'} | {note or '-'} | {where or '-'} |")


if __name__ == "__main__":
    main()
