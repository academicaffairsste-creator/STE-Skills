#!/usr/bin/env python3
"""Đọc danh sách việc (CSV/TSV/XLSX xuất từ Trello, Jira, Asana, Google Sheets, Excel)
và tạo bảng tổng hợp Markdown làm đầu vào cho báo cáo tiến độ tuần.

Script tự làm:
1. Nhận diện cột theo tên phổ biến tiếng Việt/Anh: tên việc, người phụ trách, ngày bắt đầu,
   hạn chót, ngày hoàn thành, trạng thái, % hoàn thành, mốc (milestone), trọng số, hạng mục, ghi chú.
2. Chuẩn hoá trạng thái (Xong / Đang làm / Vướng / Chưa bắt đầu) và ngày (dd/mm/yyyy).
3. Phân loại theo ngày báo cáo: đã xong trong kỳ, đang làm, trễ hạn, kế hoạch tuần sau, sắp tới, chưa có hạn.
4. Tính tiến độ thực tế (%) và tiến độ kế hoạch (%) - phần khối lượng lẽ ra phải xong đến ngày báo cáo
   (việc có ngày bắt đầu: kế hoạch tăng đều từ ngày bắt đầu đến hạn chót; việc chỉ có hạn: đến hạn mới tính 100%).
5. Gợi ý trạng thái tổng Xanh / Vàng / Đỏ theo tiêu chí trong references/tieu-chi-rag.md, kèm lý do.

Cách dùng:
    python parse_tasks.py danh_sach.csv --ngay-bao-cao 04/12/2026 [-o tong_hop.md]
    python parse_tasks.py danh_sach.xlsx --sheet "Tasks" --kieu-ngay mdy
    python parse_tasks.py danh_sach.csv --map "viec=Tên công việc,han=Deadline"

Mã thoát: 0 = đọc được và tổng hợp xong; 1 = không đọc được file hoặc thiếu cột bắt buộc (tên việc).
"""
import argparse
import csv
import io
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

# ----------------------------------------------------------------- nhận diện cột
COLUMN_SYNONYMS = {
    "viec": ["ten viec", "ten cong viec", "cong viec", "viec", "nhiem vu", "ten nhiem vu", "task", "task name",
             "name", "title", "summary", "tieu de", "noi dung", "card name", "issue", "dau viec", "hang muc cong viec"],
    "nguoi": ["nguoi phu trach", "phu trach", "nguoi thuc hien", "thuc hien", "nguoi lam", "assignee", "owner",
              "assigned to", "members", "member", "pic", "responsible", "nguoi chiu trach nhiem"],
    "bat_dau": ["ngay bat dau", "bat dau", "start date", "start", "start on", "tu ngay"],
    "han": ["han chot", "han", "deadline", "due date", "due", "ngay het han", "han hoan thanh", "ngay ket thuc",
            "ket thuc", "end date", "den ngay", "ngay den han", "target date"],
    "xong_ngay": ["ngay hoan thanh", "ngay xong", "completed at", "completed", "date completed", "resolved",
                  "resolution date", "done date", "finished"],
    "trang_thai": ["trang thai", "tinh trang", "status", "list", "list name", "section/column", "section", "cot"],
    "pct": ["% hoan thanh", "phan tram hoan thanh", "ti le hoan thanh", "ty le hoan thanh", "tien do", "% complete",
            "percent complete", "progress", "%", "pct", "hoan thanh (%)", "tien do (%)"],
    "moc": ["moc", "moc quan trong", "milestone", "la moc", "is milestone", "loai", "type", "issue type", "kieu"],
    "trong_so": ["trong so", "weight", "uoc luong", "estimate", "story points", "so gio", "gio", "effort",
                 "original estimate", "cong"],
    "nhom": ["hang muc", "giai doan", "phase", "epic", "nhom", "module", "phan he", "workstream", "parent"],
    "ghi_chu": ["ghi chu", "notes", "note", "description", "mo ta", "comment", "nhan xet"],
}
LABELS = {
    "viec": "Tên việc", "nguoi": "Người phụ trách", "bat_dau": "Ngày bắt đầu", "han": "Hạn chót",
    "xong_ngay": "Ngày hoàn thành", "trang_thai": "Trạng thái", "pct": "% hoàn thành", "moc": "Mốc",
    "trong_so": "Trọng số", "nhom": "Hạng mục", "ghi_chu": "Ghi chú",
}

STATUS_WORDS = {
    "xong": ["xong", "hoan thanh", "da xong", "done", "complete", "completed", "closed", "resolved", "finished",
             "da giao", "da nghiem thu", "nghiem thu xong", "da duyet", "approved"],
    "vuong": ["vuong", "blocked", "block", "tam dung", "on hold", "hold", "cho khach", "cho phan hoi",
              "waiting", "bi chan", "pending client"],
    "dang": ["dang lam", "dang thuc hien", "dang xu ly", "in progress", "doing", "review", "in review", "testing",
             "dang kiem thu", "kiem thu", "cho duyet", "qa", "dang test", "wip", "started"],
    "chua": ["chua bat dau", "chua lam", "to do", "todo", "open", "backlog", "moi", "new", "not started",
             "ke hoach", "planned", "selected for development"],
}
MILESTONE_TRUE = {"x", "co", "yes", "y", "true", "1", "moc", "milestone", "moc quan trong", "v"}

MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def norm(s) -> str:
    """Bỏ dấu tiếng Việt, chữ thường, gọn khoảng trắng."""
    s = str(s or "").replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s).strip().lower()


def detect_columns(headers, manual):
    nh = [norm(h) for h in headers]
    found, used = {}, set()
    for key, col in manual.items():
        if col in headers:
            found[key] = headers.index(col)
            used.add(headers.index(col))
    # Ưu tiên khớp chính xác, sau đó khớp "chứa"
    for exact in (True, False):
        for key, syns in COLUMN_SYNONYMS.items():
            if key in found:
                continue
            for i, h in enumerate(nh):
                if i in used or not h:
                    continue
                hit = h in syns if exact else any(len(s) > 3 and s in h for s in syns)
                if hit:
                    found[key] = i
                    used.add(i)
                    break
    return found


# ----------------------------------------------------------------- đọc file
def read_rows(path: Path, sheet):
    suf = path.suffix.lower()
    if suf in (".xlsx", ".xlsm"):
        try:
            import openpyxl
        except ImportError:
            sys.exit("Cần openpyxl để đọc Excel: pip install openpyxl (hoặc lưu file dưới dạng CSV UTF-8).")
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
    else:
        raw = path.read_bytes()
        for enc in ("utf-8-sig", "utf-16", "cp1258", "cp1252"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        sample = text[:4000]
        delim = "\t" if sample.count("\t") > sample.count(",") else (";" if sample.count(";") > sample.count(",") else ",")
        rows = list(csv.reader(io.StringIO(text), delimiter=delim))
    rows = [["" if c is None else c for c in r] for r in rows if any(str(c or "").strip() for c in r)]
    if not rows:
        return [], []
    # Dòng tiêu đề: dòng đầu tiên có >= 2 ô khớp tên cột quen thuộc (bỏ qua dòng tiêu đề bảng/ghi chú phía trên)
    hdr_idx = 0
    for i, r in enumerate(rows[:10]):
        if len(detect_columns([str(c) for c in r], {})) >= 2:
            hdr_idx = i
            break
    headers = [str(c).strip() for c in rows[hdr_idx]]
    return headers, rows[hdr_idx + 1:]


def parse_date(v, order):
    if v in (None, ""):
        return None
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = str(v).strip()
    if not s:
        return None
    if re.fullmatch(r"\d{5}(\.0+)?", s):  # số ngày kiểu Excel
        return date(1899, 12, 30) + timedelta(days=int(float(s)))
    m = re.match(r"(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})", s)
    if m:
        return _safe(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.match(r"(\d{1,2})[-/ ]([A-Za-z]{3})[a-z]*[-/ ,]+(\d{2,4})", s)  # 12/Dec/26, 12 Dec 2026
    if m and m.group(2).lower() in MONTHS:
        y = int(m.group(3)); y = y + 2000 if y < 100 else y
        return _safe(y, MONTHS[m.group(2).lower()], int(m.group(1)))
    m = re.match(r"([A-Za-z]{3})[a-z]* (\d{1,2}),? (\d{4})", s)  # Dec 12, 2026
    if m and m.group(1).lower() in MONTHS:
        return _safe(int(m.group(3)), MONTHS[m.group(1).lower()], int(m.group(2)))
    m = re.match(r"(\d{1,2})[-/.](\d{1,2})(?:[-/.](\d{2,4}))?", s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        y = int(m.group(3)) if m.group(3) else date.today().year
        y = y + 2000 if y < 100 else y
        d, mo = (b, a) if order == "mdy" else (a, b)
        return _safe(y, mo, d)
    return None


def _safe(y, m, d):
    try:
        return date(y, m, d)
    except ValueError:
        return None


def guess_date_order(values):
    """Có ô nào phần đầu > 12 thì là dd/mm; phần thứ hai > 12 thì là mm/dd."""
    dmy = mdy = 0
    for v in values:
        m = re.match(r"^\s*(\d{1,2})[-/.](\d{1,2})[-/.]\d{2,4}", str(v or ""))
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            dmy += a > 12
            mdy += b > 12
    if mdy and not dmy:
        return "mdy"
    return "dmy"


def parse_pct(v):
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return float(v) * 100 if 0 < v <= 1 else float(v)  # ô Excel định dạng % lưu 0.4 = 40%
    s = str(v).strip().replace(",", ".")
    m = re.search(r"(\d+(?:\.\d+)?)", s)
    if not m:
        return None
    x = float(m.group(1))
    if "%" not in s and x <= 1 and "." in m.group(1):
        x *= 100
    return max(0.0, min(100.0, x))


def parse_num(v):
    if v in (None, ""):
        return None
    m = re.search(r"\d+(?:[.,]\d+)?", str(v))
    return float(m.group(0).replace(",", ".")) if m else None


def classify_status(raw, pct, done_date):
    n = norm(raw)
    if re.match(r"^(chua|not |khong)", n):  # "chưa xong", "chưa hoàn thành", "not started"
        return "chua"
    for key in ("xong", "vuong", "dang", "chua"):  # khớp chính xác trước
        if n in STATUS_WORDS[key]:
            return key
    for key in ("vuong", "dang", "xong", "chua"):  # "vuong" trước để "đang chờ khách" không bị coi là đang làm
        if any(len(w) > 3 and w in n for w in STATUS_WORDS[key]):
            return key
    if (pct is not None and pct >= 100) or done_date:
        return "xong"
    if pct is not None and pct > 0:
        return "dang"
    return "chua" if not n else "khac"


# ----------------------------------------------------------------- tổng hợp
def fmt(d):
    return d.strftime("%d/%m/%Y") if d else "Chưa có"


def week_bounds(d):
    start = d - timedelta(days=d.weekday())
    return start, start + timedelta(days=6)


def cell(r, idx):
    return str(r[idx]).strip() if idx is not None and idx < len(r) and r[idx] is not None else ""


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Tổng hợp danh sách việc thành bảng đầu vào cho báo cáo tiến độ tuần.")
    ap.add_argument("file", help="File .csv / .tsv / .txt (phân tách bằng dấu phẩy, chấm phẩy hoặc tab) / .xlsx")
    ap.add_argument("--ngay-bao-cao", help="Ngày báo cáo dd/mm/yyyy (mặc định: hôm nay)")
    ap.add_argument("--tu", help="Ngày đầu kỳ báo cáo dd/mm/yyyy (mặc định: thứ Hai của tuần chứa ngày báo cáo)")
    ap.add_argument("--den", help="Ngày cuối kỳ báo cáo dd/mm/yyyy (mặc định: ngày báo cáo)")
    ap.add_argument("--sheet", help="Tên sheet (file Excel)")
    ap.add_argument("--kieu-ngay", choices=["dmy", "mdy", "auto"], default="auto",
                    help="Thứ tự ngày/tháng trong file: dmy (Việt Nam), mdy (Mỹ), auto (tự đoán)")
    ap.add_argument("--map", default="", help='Chỉ định cột thủ công: "viec=Tên cột,han=Tên cột,..."; khoá: '
                    + ", ".join(LABELS))
    ap.add_argument("--nguong-vang", type=float, default=5, help="Chậm hơn kế hoạch quá N điểm %% thì Vàng (mặc định 5)")
    ap.add_argument("--nguong-do", type=float, default=15, help="Chậm hơn kế hoạch quá N điểm %% thì Đỏ (mặc định 15)")
    ap.add_argument("-o", "--output", help="Ghi kết quả ra file .md (mặc định in ra màn hình)")
    a = ap.parse_args()

    path = Path(a.file)
    if not path.exists():
        print(f"LỖI: không tìm thấy file {path}")
        sys.exit(1)
    manual = {}
    for part in filter(None, (p.strip() for p in a.map.split(","))):
        k, _, v = part.partition("=")
        if k.strip() in LABELS:
            manual[k.strip()] = v.strip()
    headers, rows = read_rows(path, a.sheet)
    if not headers:
        print("LỖI: file rỗng hoặc không đọc được.")
        sys.exit(1)
    cols = detect_columns(headers, manual)
    if "viec" not in cols:
        print("LỖI: không nhận ra cột tên việc. Các cột trong file: " + ", ".join(headers))
        print('Dùng --map "viec=<tên cột>" để chỉ định.')
        sys.exit(1)

    order = a.kieu_ngay
    if order == "auto":
        sample = [cell(r, cols.get(k)) for r in rows for k in ("han", "bat_dau", "xong_ngay") if k in cols]
        order = guess_date_order(sample)
    today = parse_date(a.ngay_bao_cao, "dmy") if a.ngay_bao_cao else date.today()
    if not today:
        print("LỖI: --ngay-bao-cao phải dạng dd/mm/yyyy")
        sys.exit(1)
    p_start = parse_date(a.tu, "dmy") if a.tu else week_bounds(today)[0]
    p_end = parse_date(a.den, "dmy") if a.den else today
    nw_start = p_end + timedelta(days=1) if a.den else week_bounds(today)[1] + timedelta(days=1)
    nw_end = nw_start + timedelta(days=6)

    tasks, warnings = [], []
    for r in rows:
        name = cell(r, cols["viec"])
        if not name:
            continue
        pct = parse_pct(r[cols["pct"]] if "pct" in cols and cols["pct"] < len(r) else None)
        done_d = parse_date(r[cols["xong_ngay"]], order) if "xong_ngay" in cols and cols["xong_ngay"] < len(r) else None
        due = parse_date(r[cols["han"]], order) if "han" in cols and cols["han"] < len(r) else None
        raw_due = cell(r, cols.get("han"))
        if raw_due and not due:
            warnings.append(f"'{name}': không hiểu hạn chót '{raw_due}'")
        st = classify_status(cell(r, cols.get("trang_thai")), pct, done_d)
        if st == "xong":
            pct = 100.0
        elif st == "khac":
            warnings.append(f"'{name}': không nhận ra trạng thái '{cell(r, cols.get('trang_thai'))}', tạm coi là đang làm")
            st = "dang"
        mraw = norm(cell(r, cols.get("moc")))
        is_ms = bool(mraw) and (mraw in MILESTONE_TRUE or "milestone" in mraw or mraw.startswith("moc"))
        if not is_ms and re.match(r"^(\[?moc\]?|milestone)\b", norm(name)):
            is_ms = True
        w = parse_num(cell(r, cols.get("trong_so"))) if "trong_so" in cols else None
        tasks.append({
            "bd": parse_date(r[cols["bat_dau"]], order) if "bat_dau" in cols and cols["bat_dau"] < len(r) else None,
            "ten": name, "nguoi": cell(r, cols.get("nguoi")) or "Chưa giao", "han": due, "xong": done_d,
            "st": st, "pct": pct, "moc": is_ms, "w": w if w is not None and w >= 0 else 1.0,
            "nhom": cell(r, cols.get("nhom")), "ghi_chu": cell(r, cols.get("ghi_chu")),
        })
    if not tasks:
        print("LỖI: không có dòng việc nào có tên.")
        sys.exit(1)

    has_pct = "pct" in cols
    no_pct_progress = [t for t in tasks if t["st"] in ("dang", "vuong") and t["pct"] is None]
    for t in tasks:
        if t["pct"] is None:
            t["pct"] = 0.0

    # ---- phân loại
    done_in_period, done_unknown_date, overdue, doing, blocked, next_week, later, no_due = [], [], [], [], [], [], [], []
    for t in tasks:
        if t["st"] == "xong":
            ref = t["xong"] or (t["han"] if not t["xong"] and "xong_ngay" not in cols else None)
            if ref and p_start <= ref <= p_end:
                done_in_period.append(t)
            elif not ref:
                done_unknown_date.append(t)
            continue
        if t["han"] is None:
            no_due.append(t)
        elif t["han"] < today:
            overdue.append(t)
        elif nw_start <= t["han"] <= nw_end:
            next_week.append(t)
        elif t["han"] > nw_end:
            if t["bd"] and nw_start <= t["bd"] <= nw_end:
                next_week.append(t)  # hạn xa hơn nhưng bắt đầu trong tuần sau
            else:
                later.append(t)
        if t["st"] == "vuong":
            blocked.append(t)
        elif t["st"] == "dang" and t not in overdue:
            doing.append(t)

    total_w = sum(t["w"] for t in tasks) or 1.0
    actual = sum(t["w"] * t["pct"] / 100 for t in tasks) / total_w * 100
    dated = [t for t in tasks if t["han"]]
    dated_w = sum(t["w"] for t in dated)

    def planned_frac(t):
        # Có ngày bắt đầu: khối lượng kế hoạch tăng đều từ ngày bắt đầu đến hạn chót; không có: đến hạn mới tính
        if t["han"] <= today:
            return 1.0
        if t["bd"] and t["bd"] < t["han"]:
            return max(0.0, min(1.0, ((today - t["bd"]).days + 1) / ((t["han"] - t["bd"]).days + 1)))
        return 0.0
    planned = (sum(t["w"] * planned_frac(t) for t in dated) / dated_w * 100) if dated_w else None
    gap = actual - planned if planned is not None else None
    milestones = [t for t in tasks if t["moc"]]
    ms_late = [t for t in milestones if t["st"] != "xong" and t["han"] and t["han"] < today]

    # ---- gợi ý RAG
    level, reasons = 0, []
    if gap is not None:
        if gap < -a.nguong_do:
            level = max(level, 2); reasons.append(f"Chậm {abs(gap):.0f} điểm % so với kế hoạch (> {a.nguong_do:g}) → Đỏ")
        elif gap < -a.nguong_vang:
            level = max(level, 1); reasons.append(f"Chậm {abs(gap):.0f} điểm % so với kế hoạch (> {a.nguong_vang:g}) → Vàng")
        else:
            reasons.append(f"Lệch kế hoạch {gap:+.0f} điểm % (trong ngưỡng ±{a.nguong_vang:g}) → Xanh")
    for t in ms_late:
        days = (today - t["han"]).days
        lv = 2 if days > 7 else 1
        level = max(level, lv)
        reasons.append(f"Mốc '{t['ten']}' trễ {days} ngày → {'Đỏ' if lv == 2 else 'Vàng'}")
    open_tasks = [t for t in tasks if t["st"] != "xong"]
    if open_tasks and len(overdue) / len(open_tasks) > 0.2:
        level = max(level, 1)
        reasons.append(f"{len(overdue)}/{len(open_tasks)} việc chưa xong đã quá hạn (> 20%) → ít nhất Vàng")
    if blocked:
        level = max(level, 1)
        reasons.append(f"{len(blocked)} việc đang vướng/chờ → ít nhất Vàng (kiểm tra có ảnh hưởng mốc không)")
    if not has_pct and gap is not None and gap < -a.nguong_vang:
        reasons.append("Không có cột % hoàn thành nên việc đang làm tính 0%: chênh lệch có thể bị phóng đại - "
                       "hỏi % thực tế của việc đang làm trước khi chốt màu")
    rag = ["Xanh", "Vàng", "Đỏ"][level]

    # ---- in kết quả
    out = []
    P = out.append
    P(f"# TỔNG HỢP DANH SÁCH VIỆC - đầu vào báo cáo tiến độ")
    P("")
    P(f"- File: `{path.name}` - {len(tasks)} việc")
    P(f"- Ngày báo cáo: {fmt(today)} | Kỳ báo cáo: {fmt(p_start)} - {fmt(p_end)} | Tuần sau: {fmt(nw_start)} - {fmt(nw_end)}")
    P(f"- Kiểu ngày trong file: {'ngày/tháng (dd/mm)' if order == 'dmy' else 'tháng/ngày (mm/dd)'}")
    P("- Cột nhận diện: " + "; ".join(f"{LABELS[k]} = '{headers[i]}'" for k, i in cols.items()))
    missing = [LABELS[k] for k in ("nguoi", "han", "trang_thai", "pct") if k not in cols]
    if missing:
        P("- Không có cột: " + ", ".join(missing))
    P("")
    P("## Chỉ số tiến độ")
    P("")
    P("| Chỉ số | Giá trị |")
    P("|---|---|")
    P(f"| Tổng số việc | {len(tasks)} |")
    P(f"| Đã xong | {sum(t['st'] == 'xong' for t in tasks)} |")
    P(f"| Tiến độ thực tế | {actual:.0f}% |")
    P(f"| Tiến độ kế hoạch (đến {fmt(today)}) | {planned:.0f}% |" if planned is not None else "| Tiến độ kế hoạch | Không tính được (thiếu hạn chót) |")
    P(f"| Chênh lệch | {gap:+.0f} điểm % |" if gap is not None else "| Chênh lệch | Không tính được |")
    P(f"| Việc trễ hạn | {len(overdue)} |")
    P(f"| Việc đang vướng/chờ | {len(blocked)} |")
    P(f"| Cách tính | {'Theo trọng số' if 'trong_so' in cols else 'Mỗi việc trọng số như nhau'}; "
      f"{'% lấy từ cột % hoàn thành' if has_pct else 'việc xong = 100%, việc khác = 0%'} |")
    P("")
    P(f"**Gợi ý trạng thái tổng: {rag}**")
    P("")
    for x in reasons:
        P(f"- {x}")
    P("- Lưu ý: đây là gợi ý theo số liệu. Người lập báo cáo cần đối chiếu thêm rủi ro, phạm vi, ngân sách "
      "(xem references/tieu-chi-rag.md) trước khi chốt.")
    P("")

    def table(title, items, cols_spec):
        P(f"## {title} ({len(items)})")
        P("")
        if not items:
            P("Không có")
            P("")
            return
        P("| " + " | ".join(h for h, _ in cols_spec) + " |")
        P("|" + "---|" * len(cols_spec))
        for t in sorted(items, key=lambda x: (x["han"] or date.max, x["ten"])):
            P("| " + " | ".join(str(f(t)).replace("|", "/") for _, f in cols_spec) + " |")
        P("")

    base = [("Việc", lambda t: ("[Mốc] " if t["moc"] else "") + t["ten"]), ("Người phụ trách", lambda t: t["nguoi"]),
            ("Hạn chót", lambda t: fmt(t["han"]))]
    if any(t["nhom"] for t in tasks):
        base.insert(1, ("Hạng mục", lambda t: t["nhom"] or "-"))
    note = ("Ghi chú", lambda t: t["ghi_chu"] or "-")
    table("Đã xong trong kỳ", done_in_period, base + [("Ngày xong", lambda t: fmt(t["xong"]) if t["xong"] else "theo hạn")])
    if done_unknown_date:
        table("Đã xong nhưng không rõ ngày xong (hỏi lại có thuộc kỳ này không)", done_unknown_date, base)
    table("Trễ hạn (chưa xong, hạn trước ngày báo cáo)", overdue,
          base + [("Trễ (ngày)", lambda t: (today - t["han"]).days), ("%", lambda t: f"{t['pct']:.0f}%"), note])
    table("Đang vướng / chờ", blocked, base + [("%", lambda t: f"{t['pct']:.0f}%"), note])
    table("Đang làm, chưa đến hạn", doing, base + [("%", lambda t: f"{t['pct']:.0f}%")])
    table("Kế hoạch tuần sau (hạn hoặc ngày bắt đầu trong tuần sau)", next_week,
          base + [("Bắt đầu", lambda t: fmt(t["bd"]) if t["bd"] else "-"), ("%", lambda t: f"{t['pct']:.0f}%")])
    table("Mốc quan trọng", milestones, base + [("Trạng thái", lambda t: (
        "Đã xong" if t["st"] == "xong" else ("Trễ" if t in ms_late else ("Đang làm" if t["pct"] else "Chưa bắt đầu")))),
        ("%", lambda t: f"{t['pct']:.0f}%")])
    if no_due:
        table("Chưa có hạn chót (cần bổ sung)", no_due, base)
    P(f"## Sau tuần sau: {len(later)} việc")
    P("")
    groups = {}
    for t in tasks:
        groups.setdefault(t["nguoi"], [0, 0, 0])
        groups[t["nguoi"]][0] += 1
        groups[t["nguoi"]][1] += t["st"] == "xong"
        groups[t["nguoi"]][2] += t in overdue
    P("## Theo người phụ trách")
    P("")
    P("| Người phụ trách | Số việc | Đã xong | Trễ hạn |")
    P("|---|---|---|---|")
    for k, v in sorted(groups.items()):
        P(f"| {k} | {v[0]} | {v[1]} | {v[2]} |")
    P("")
    if no_pct_progress and has_pct:
        warnings.append(f"{len(no_pct_progress)} việc đang làm nhưng trống % → tính 0% (tiến độ thực tế có thể thấp hơn thực)")
    if not has_pct:
        warnings.append("File không có cột % hoàn thành: việc đang làm tính 0%, tiến độ thực tế chỉ phản ánh việc đã xong")
    if "xong_ngay" not in cols:
        warnings.append("Không có cột ngày hoàn thành: việc đã xong được xếp vào kỳ theo hạn chót - kiểm tra lại")
    if warnings:
        P("## Cảnh báo dữ liệu")
        P("")
        for w in warnings:
            P(f"- {w}")
        P("")
    text = "\n".join(out)
    if a.output:
        Path(a.output).write_text(text, encoding="utf-8")
        print(f"Đã ghi {a.output}: {len(tasks)} việc, gợi ý trạng thái {rag}, thực tế {actual:.0f}%"
              + (f", kế hoạch {planned:.0f}%" if planned is not None else ""))
    else:
        print(text)


if __name__ == "__main__":
    main()
