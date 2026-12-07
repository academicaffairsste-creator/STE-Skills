#!/usr/bin/env python3
"""Lập bảng deadline ngược từ ngày sự kiện và chia việc cân tải cho thành viên CLB.

Đầu vào:
  - File danh sách việc: .csv, .yaml/.yml hoặc .md (bảng Markdown đầu tiên có cột "Việc" và "Ban").
    Cột nhận diện (không phân biệt hoa thường, có dấu hay không dấu):
      Mã | Việc | Ban | Mốc | Thời lượng | Phụ thuộc | Điểm tải | Phối hợp | Người phụ trách | Kết quả cần có
    * Mốc: hạn chót so với ngày sự kiện: "T-21" (21 ngày trước), "21", "D" (ngày sự kiện),
      "D+3" (3 ngày sau), hoặc ngày cụ thể dd/mm/yyyy. Để trống: tự suy ra từ việc phụ thuộc vào nó.
    * Thời lượng: số ngày lịch cần để làm (mặc định 1).
    * Phụ thuộc: mã các việc phải XONG TRƯỚC khi bắt đầu việc này, cách nhau bởi dấu phẩy.
    * Điểm tải: 1 nhẹ / 2 vừa / 3 nặng (mặc định 1) - dùng để cân tải.
    * Người phụ trách: điền sẵn nếu muốn cố định, để trống để script tự chia.
    * Trạng thái: ghi "Xong" cho việc đã làm xong (không tính trễ, không tính tải).
  - File thành viên (tuỳ chọn): .csv hoặc .md với cột
      Họ tên | Ban | Vai trò | Lịch bận | Hệ số | Hỗ trợ ban
    * Vai trò chứa "Trưởng" là trưởng ban (người duyệt - A trong RACI).
    * Lịch bận: "14/12-16/12; 20/12" (lịch thi, lịch học...).
    * Hệ số: sức nhận việc tương đối (mặc định 1; trưởng ban 0.7; trưởng BTC 0.5).
    * Hỗ trợ ban: ban khác có thể nhận việc khi ban đó thiếu người.

Đầu ra: bảng Markdown (in ra màn hình hoặc -o file.md) và file CSV (UTF-8 có BOM, mở được
bằng Google Sheets / Excel) gồm ngày bắt đầu, hạn chót thực tế, mốc T-n, người phụ trách (R),
phối hợp (C), người duyệt (A), số ngày dự phòng, đường găng và bảng cân tải.

Cách dùng:
  python backward_schedule.py viec.csv --event-date 20/12/2026 [--members thanh_vien.csv]
         [--today 16/11/2026] [--max-load 8] [--max-parallel 3] [--avoid-weekend]
         [--vn-holidays] [--holidays 01/01/2027,...] [--compress] [-o ke_hoach.md] [--csv ke_hoach.csv]
  --compress: còn ít ngày hơn quy trình chuẩn (ví dụ còn 13 ngày) thì nén mốc T-n và thời lượng theo tỉ lệ.

Mã thoát: 0 = lập được kế hoạch, 1 = có lỗi (vòng lặp phụ thuộc, việc không có người, quá tải,
thiếu cột, ngày sai).
"""
import argparse
import csv
import io
import math
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

WEEKDAY = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "CN"]


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "")).replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


TASK_ALIASES = {
    "ma": ["ma", "ma viec", "id", "stt ma"],
    "viec": ["viec", "ten viec", "cong viec", "task", "hang muc"],
    "ban": ["ban", "ban phu trach", "team"],
    "moc": ["moc", "han", "han chot", "deadline", "so ngay truoc", "truoc su kien"],
    "thoi_luong": ["thoi luong", "thoi luong ngay", "so ngay", "duration", "so ngay lam"],
    "phu_thuoc": ["phu thuoc", "viec truoc", "depends", "dependencies", "can xong truoc"],
    "diem": ["diem", "diem tai", "tai", "khoi luong", "effort"],
    "phoi_hop": ["phoi hop", "c", "ho tro"],
    "nguoi": ["nguoi phu trach", "phu trach", "nguoi lam", "owner", "r"],
    "ket_qua": ["ket qua", "ket qua can co", "dau ra", "output"],
    "trang_thai": ["trang thai", "tinh trang", "status"],
}
MEMBER_ALIASES = {
    "ten": ["ho ten", "ten", "thanh vien", "name"],
    "ban": ["ban"],
    "vai_tro": ["vai tro", "chuc vu", "role"],
    "lich_ban": ["lich ban", "lich thi", "ban lich", "busy", "ngay ban"],
    "he_so": ["he so", "suc nhan viec", "capacity"],
    "ho_tro": ["ho tro ban", "ho tro", "ban phu"],
}


def map_columns(header, aliases):
    out = {}
    nh = [norm(h) for h in header]
    for key, names in aliases.items():
        for i, h in enumerate(nh):
            if h in names or any(h == n or h.startswith(n + " ") for n in names):
                if i not in out.values():
                    out[key] = i
                    break
    return out


def parse_md_tables(text):
    tables, cur = [], []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            cur.append(line.strip())
        else:
            if cur:
                tables.append(cur)
            cur = []
    if cur:
        tables.append(cur)
    result = []
    for t in tables:
        if len(t) < 2:
            continue
        rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in t]
        body = [r for r in rows[1:] if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in r)]
        result.append((rows[0], body))
    return result


def parse_simple_yaml(text):
    """YAML tối giản: danh sách các mục '- khoa: gia tri'. Dùng PyYAML nếu có."""
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(text)
        if isinstance(data, dict):
            data = data.get("viec") or data.get("tasks") or next(iter(data.values()))
        return data
    except ImportError:
        pass
    items, cur = [], None
    for raw in text.splitlines():
        line = raw.split(" #")[0].rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        m = re.match(r"^\s*-\s+([\w ]+):\s*(.*)$", line)
        if m:
            cur = {}
            items.append(cur)
        else:
            m = re.match(r"^\s+([\w ]+):\s*(.*)$", line)
        if m and cur is not None:
            v = m.group(2).strip().strip("'\"")
            if v.startswith("[") and v.endswith("]"):
                v = ", ".join(x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip())
            cur[m.group(1).strip()] = v
    return items


def read_rows(path, aliases, must):
    p = Path(path)
    text = p.read_text(encoding="utf-8-sig")
    ext = p.suffix.lower()
    if ext in (".yaml", ".yml"):
        data = parse_simple_yaml(text) or []
        header = sorted({k for d in data for k in d.keys()}, key=str)
        rows = [[("" if d.get(h) is None else (", ".join(map(str, d[h])) if isinstance(d.get(h), list) else str(d.get(h)))) for h in header] for d in data]
    elif ext == ".md":
        header, rows = None, []
        for h, body in parse_md_tables(text):
            cols = map_columns(h, aliases)
            if all(k in cols for k in must):
                header, rows = h, body
                break
        if header is None:
            raise ValueError(f"{p.name}: không tìm thấy bảng Markdown có cột {', '.join(must)}")
    else:
        try:
            dialect = csv.Sniffer().sniff(text[:2048], delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        reader = list(csv.reader(io.StringIO(text), dialect))
        reader = [r for r in reader if any(c.strip() for c in r)]
        header, rows = reader[0], reader[1:]
    cols = map_columns(header, aliases)
    missing = [k for k in must if k not in cols]
    if missing:
        raise ValueError(f"{p.name}: thiếu cột {', '.join(missing)} (đang có: {', '.join(header)})")
    out = []
    for r in rows:
        d = {k: (r[i].strip() if i < len(r) else "") for k, i in cols.items()}
        out.append(d)
    return out


def parse_date(s, ref_year=None):
    s = s.strip()
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%d/%m/%y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})", s)
    if m and ref_year:
        return date(ref_year, int(m.group(2)), int(m.group(1)))
    raise ValueError(f"ngày '{s}' không đúng dạng dd/mm/yyyy")


def parse_moc(s, event):
    """Trả về hạn chót (date) hoặc None nếu để trống."""
    s = (s or "").strip()
    if not s or s in ("-", "—"):
        return None
    n = norm(s).replace(" ", "")
    if n in ("d", "ngayd", "ngaysukien"):
        return event
    m = re.fullmatch(r"t-?(\d+)", n) or re.fullmatch(r"(\d+)", n)
    if m and not re.search(r"[/]", s):
        return event - timedelta(days=int(m.group(1)))
    m = re.fullmatch(r"(?:d|sausukien)\+?(\d+)", n)
    if m:
        return event + timedelta(days=int(m.group(1)))
    return parse_date(s, event.year)


def label(d, event):
    k = (event - d).days
    return "D" if k == 0 else (f"T-{k}" if k > 0 else f"D+{-k}")


def fmt(d):
    return d.strftime("%d/%m/%Y")


def parse_busy(s, year):
    ranges = []
    s = re.sub(r"\([^)]*\)", "", s or "")
    for part in re.split(r"[;\n]+|,(?!\d)", s):
        part = part.strip()
        if not part or norm(part) in ("khong", "khong co", "-"):
            continue
        bits = re.split(r"\s*(?:-|–|đến|den)\s*", part)
        try:
            a = parse_date(bits[0], year)
            b = parse_date(bits[1], year) if len(bits) > 1 else a
        except ValueError:
            continue
        ranges.append((a, b))
    return ranges


def overlap_days(a1, b1, ranges):
    n = 0
    for a2, b2 in ranges:
        lo, hi = max(a1, a2), min(b1, b2)
        if lo <= hi:
            n += (hi - lo).days + 1
    return n


def find_cycle(tasks):
    color = {k: 0 for k in tasks}
    stack = []

    def dfs(u):
        color[u] = 1
        stack.append(u)
        for v in tasks[u]["deps"]:
            if color.get(v) == 1:
                return stack[stack.index(v):] + [v]
            if color.get(v) == 0:
                c = dfs(v)
                if c:
                    return c
        stack.pop()
        color[u] = 2
        return None

    for k in tasks:
        if color[k] == 0:
            c = dfs(k)
            if c:
                return c
    return None


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Lập deadline ngược + chia việc cân tải cho sự kiện CLB.")
    ap.add_argument("tasks", help="File việc .csv / .yaml / .md")
    ap.add_argument("--event-date", required=True, help="Ngày sự kiện dd/mm/yyyy")
    ap.add_argument("--members", help="File thành viên .csv / .md")
    ap.add_argument("--today", help="Ngày lập kế hoạch dd/mm/yyyy (mặc định hôm nay)")
    ap.add_argument("--max-load", type=float, help="Ngưỡng điểm tải tối đa / người (mặc định tự tính)")
    ap.add_argument("--max-parallel", type=int, default=3, help="Số việc chạy song song tối đa / người (cảnh báo)")
    ap.add_argument("--warn-weekend", action="store_true", help="Ghi chú các hạn chót rơi vào Thứ 7 / Chủ nhật")
    ap.add_argument("--avoid-weekend", action="store_true", help="Dời hạn chót rơi vào T7/CN/ngày lễ lên ngày làm việc trước đó")
    ap.add_argument("--vn-holidays", action="store_true", help="Tính các ngày lễ dương lịch cố định: 01/01, 30/04, 01/05, 02/09")
    ap.add_argument("--compress", action="store_true",
                    help="Nén các mốc T-n và thời lượng theo tỉ lệ khi thời gian còn lại ngắn hơn quy trình chuẩn")
    ap.add_argument("--holidays", default="", help="Ngày nghỉ thêm, cách nhau dấu phẩy (dd/mm/yyyy)")
    ap.add_argument("-o", "--output", help="Ghi bảng Markdown ra file")
    ap.add_argument("--csv", help="Ghi bảng phân công ra file CSV")
    args = ap.parse_args()

    errors, warns = [], []
    try:
        event = parse_date(args.event_date)
        today = parse_date(args.today) if args.today else date.today()
    except ValueError as e:
        print("LỖI:", e)
        sys.exit(1)

    holidays = set()
    for s in filter(None, [x.strip() for x in args.holidays.split(",")]):
        try:
            holidays.add(parse_date(s, event.year))
        except ValueError as e:
            errors.append(f"--holidays: {e}")
    if args.vn_holidays:
        for y in {today.year, event.year, event.year + 1}:
            for dd, mm in ((1, 1), (30, 4), (1, 5), (2, 9)):
                holidays.add(date(y, mm, dd))

    def off_day(d):
        return d.weekday() >= 5 or d in holidays

    # ---- Đọc việc
    try:
        raw = read_rows(args.tasks, TASK_ALIASES, ["viec", "ban"])
    except (ValueError, OSError) as e:
        print("LỖI:", e)
        sys.exit(1)
    tasks, order = {}, []
    for i, r in enumerate(raw, 1):
        if not r.get("viec"):
            continue
        tid = r.get("ma") or f"V{i:02d}"
        if tid in tasks:
            errors.append(f"Mã việc trùng: {tid}")
            continue
        try:
            moc = parse_moc(r.get("moc", ""), event)
        except ValueError as e:
            errors.append(f"{tid}: mốc {e}")
            moc = None
        try:
            dur = max(1, int(float(r.get("thoi_luong") or 1)))
        except ValueError:
            errors.append(f"{tid}: thời lượng '{r.get('thoi_luong')}' không phải số")
            dur = 1
        try:
            pts = float(r.get("diem") or 1)
        except ValueError:
            pts = 1
        deps = [d.strip() for d in re.split(r"[,;]", r.get("phu_thuoc", "")) if d.strip() and d.strip() not in ("-", "—")]
        done = norm(r.get("trang_thai", "")) in ("xong", "da xong", "hoan thanh", "da hoan thanh", "done")
        tasks[tid] = dict(id=tid, name=r["viec"], ban=r["ban"], moc=moc, dur=dur, pts=pts, deps=deps, done=done,
                          coop=r.get("phoi_hop", ""), owner=r.get("nguoi", ""), out=r.get("ket_qua", ""), notes=[])
        order.append(tid)

    if args.compress:
        horizon = (event - today).days
        offs = [(event - t["moc"]).days for t in tasks.values() if t["moc"] and t["moc"] < event and not t["done"]]
        if offs and max(offs) > horizon - 1 and horizon > 1:
            f = (horizon - 1) / max(offs)
            for t in tasks.values():
                if t["done"]:
                    continue
                old_moc = t["moc"]
                if t["moc"] and t["moc"] < event:
                    k = (event - t["moc"]).days
                    t["moc"] = event - timedelta(days=max(1, round(k * f)))
                nd = max(1, round(t["dur"] * f))
                if nd != t["dur"] or old_moc != t["moc"]:
                    t["notes"].append("đã nén")
                t["dur"] = nd
            warns.append(f"Đã nén mốc và thời lượng theo tỉ lệ {f:.2f} (còn {horizon} ngày, quy trình chuẩn cần {max(offs) + 1}). "
                         "Rà lại việc nào có thể bỏ hoặc làm song song.")
    for t in tasks.values():
        bad = [d for d in t["deps"] if d not in tasks]
        if bad:
            errors.append(f"{t['id']}: phụ thuộc vào mã không tồn tại: {', '.join(bad)}")
            t["deps"] = [d for d in t["deps"] if d in tasks]

    cyc = find_cycle(tasks)
    if cyc:
        print("LỖI: Vòng lặp phụ thuộc:", " → ".join(cyc))
        print("Sửa cột Phụ thuộc để không có việc nào (gián tiếp) phụ thuộc chính nó rồi chạy lại.")
        sys.exit(1)

    succ = {k: [] for k in tasks}
    for t in tasks.values():
        for d in t["deps"]:
            succ[d].append(t["id"])

    # ---- Lùi ngược: hạn chót muộn nhất (LF) và ngày bắt đầu muộn nhất (LS)
    memo = {}

    def lf(tid):
        if tid in memo:
            return memo[tid]
        t = tasks[tid]
        cands = [t["moc"]] if t["moc"] else []
        cands += [lf(s) - timedelta(days=tasks[s]["dur"]) for s in succ[tid]]
        d = min(cands) if cands else event - timedelta(days=1)
        if not t["moc"] and not succ[tid]:
            t["notes"].append("không có mốc, mặc định T-1")
        if args.avoid_weekend and d != event and off_day(d) and d < event:
            orig = d
            while off_day(d):
                d -= timedelta(days=1)
            t["notes"].append(f"hạn dời từ {fmt(orig)} (ngày nghỉ)")
        memo[tid] = d
        return d

    for tid in order:
        t = tasks[tid]
        t["due"] = lf(tid)
        t["ls"] = t["due"] - timedelta(days=t["dur"] - 1)
        if t["moc"] and t["due"] < t["moc"]:
            t["notes"].append(f"hạn sớm hơn mốc gốc {label(t['moc'], event)} vì việc sau cần")

    # ---- Tiến từ hôm nay: ngày bắt đầu sớm nhất (ES) để tính dự phòng
    es_memo = {}

    def ef(tid):
        if tid in es_memo:
            return es_memo[tid]
        t = tasks[tid]
        if t["done"]:
            t["es"] = t["ls"]
            es_memo[tid] = today - timedelta(days=1)
            return es_memo[tid]
        es = max([today] + [ef(d) + timedelta(days=1) for d in t["deps"]])
        t["es"] = es
        es_memo[tid] = es + timedelta(days=t["dur"] - 1)
        return es_memo[tid]

    for tid in order:
        ef(tid)
    late, urgent = [], []
    for tid in order:
        t = tasks[tid]
        t["slack"] = (t["ls"] - t["es"]).days
        t["start"] = max(t["ls"], today) if t["slack"] >= 0 else t["es"]
        if t["done"]:
            t["start"], t["slack"], t["status"] = t["ls"], 0, "ĐÃ XONG"
            continue
        if t["due"] < today:
            t["status"] = "QUÁ HẠN"
            late.append(tid)
        elif t["slack"] < 0:
            t["status"] = "KHÔNG KỊP"
            late.append(tid)
        elif t["ls"] < today:
            t["status"] = "GẤP"
            urgent.append(tid)
        else:
            t["status"] = ""
        if t["slack"] < 0:
            # Không kịp theo mốc gốc: xếp lại theo ngày sớm nhất có thể làm, không dùng ngày đã qua.
            t["orig_due"] = t["due"]
            t["start"] = t["es"]
            t["due"] = t["es"] + timedelta(days=t["dur"] - 1)
            t["notes"].append(f"hạn gốc {fmt(t['orig_due'])} ({label(t['orig_due'], event)}) không kịp, trễ {-t['slack']} ngày: "
                              "rút thời lượng / làm song song / thêm người")
            if t["due"] > event >= t["orig_due"]:
                errors.append(f"{tid}: xếp sớm nhất cũng xong {fmt(t['due'])}, SAU ngày sự kiện. Phải cắt bớt hoặc đổi cách làm.")
        if t["due"] != event:
            if t["due"] in holidays:
                t["notes"].append("hạn rơi vào ngày lễ")
            elif args.warn_weekend and t["due"].weekday() >= 5:
                t["notes"].append(f"hạn rơi vào {WEEKDAY[t['due'].weekday()]}")

    # ---- Đường găng: chuỗi việc nối nhau có dự phòng nhỏ nhất
    active = [k for k in order if not tasks[k]["done"]]
    min_slack = min((tasks[k]["slack"] for k in active), default=0)
    crit = {k for k in active if tasks[k]["slack"] == min_slack}
    path = []
    cur = max(crit, key=lambda k: (tasks[k]["due"], k)) if crit else None
    while cur:
        path.append(cur)
        preds = [d for d in tasks[cur]["deps"] if d in crit]
        cur = max(preds, key=lambda k: (tasks[k]["due"], k)) if preds else None
    path.reverse()
    tight = [k for k in sorted(active, key=lambda k: tasks[k]["due"])
             if tasks[k]["slack"] <= min_slack + 2 and k not in path]

    # ---- Thành viên + phân công
    members = []
    if args.members:
        try:
            mraw = read_rows(args.members, MEMBER_ALIASES, ["ten", "ban"])
        except (ValueError, OSError) as e:
            print("LỖI:", e)
            sys.exit(1)
        for r in mraw:
            if not r.get("ten"):
                continue
            role = r.get("vai_tro", "")
            lead = "truong" in norm(role)
            try:
                cap = float(r.get("he_so") or (0.5 if "btc" in norm(role) or "chu nhiem" in norm(role) else 0.7 if lead else 1))
            except ValueError:
                cap = 1
            members.append(dict(name=r["ten"], ban=r["ban"], role=role, lead=lead, cap=max(cap, 0.1),
                                busy=parse_busy(r.get("lich_ban", ""), event.year),
                                help=[norm(x) for x in re.split(r"[,;]", r.get("ho_tro", "")) if x.strip()],
                                pts=0.0, tasks=[]))
    by_name = {norm(m["name"]): m for m in members}
    bans = []
    for tid in order:
        if tasks[tid]["ban"] not in bans:
            bans.append(tasks[tid]["ban"])
    leads = {}
    for b in bans:
        ls_ = [m for m in members if norm(m["ban"]) == norm(b) and m["lead"]]
        leads[b] = ls_[0]["name"] if ls_ else ""
        if members and not ls_:
            errors.append(f"Ban '{b}' chưa có trưởng ban (cột Vai trò chứa 'Trưởng').")
    if members:
        for b in {m["ban"] for m in members}:
            if norm(b) not in {norm(x) for x in bans}:
                warns.append(f"Ban '{b}' có thành viên nhưng không có việc nào trong danh sách.")

    head = next((m["name"] for m in members if m["lead"] and ("btc" in norm(m["role"]) or "chu nhiem" in norm(m["role"])
                 or "to chuc" in norm(m["ban"]))), "")
    max_load = None
    if members:
        total = sum(t["pts"] for t in tasks.values())
        cap_sum = sum(m["cap"] for m in members)
        avg = total / cap_sum if cap_sum else 0
        max_load = args.max_load or max(math.ceil(avg * 1.5), max((t["pts"] for t in tasks.values()), default=1))

    assign_order = sorted(order, key=lambda k: (tasks[k]["start"], -tasks[k]["pts"]))
    for tid in assign_order:
        t = tasks[tid]
        t["lead"] = leads.get(t["ban"], "")
        if not members:
            t["owner"] = t["owner"] or ""
            continue
        if t["done"]:
            t["owner"] = t["owner"] or "Đã xong"
            continue
        if t["owner"]:
            m = by_name.get(norm(t["owner"]))
            if m:
                m["pts"] += t["pts"]
                m["tasks"].append(tid)
            else:
                warns.append(f"{tid}: người phụ trách '{t['owner']}' không có trong danh sách thành viên.")
            continue
        pool = [m for m in members if norm(m["ban"]) == norm(t["ban"])]
        helpers = [m for m in members if norm(t["ban"]) in m["help"]]
        best = None
        span = (t["due"] - t["start"]).days + 1
        # Lượt 1: người trong ban còn dưới ngưỡng; lượt 2: người hỗ trợ từ ban khác còn dưới ngưỡng;
        # lượt 3: người trong ban dù vượt ngưỡng (sẽ báo quá tải để trưởng BTC xử lý).
        for group, check_limit in ((pool, True), ([m for m in helpers if m not in pool], True), (pool, False)):
            best_score = None
            for m in group:
                ov = overlap_days(t["start"], t["due"], m["busy"])
                if ov >= span:
                    continue  # bận suốt thời gian làm việc
                if check_limit and m["pts"] + t["pts"] > max_load:
                    continue
                score = (m["pts"] + t["pts"]) / m["cap"] + 2.0 * ov / span
                if best_score is None or score < best_score:
                    best, best_score = m, score
            if best:
                break
        if best is None:
            t["owner"] = ""
            errors.append(f"{tid} '{t['name']}': không có thành viên ban '{t['ban']}' rảnh để nhận.")
            continue
        t["owner"] = best["name"]
        best["pts"] += t["pts"]
        best["tasks"].append(tid)
        ov = overlap_days(t["start"], t["due"], best["busy"])
        if ov:
            t["notes"].append(f"người làm bận {ov} ngày trong thời gian này")
        if best not in pool:
            t["notes"].append(f"mượn người từ ban {best['ban']}")

    # ---- Người duyệt (A): trưởng ban; nếu trưởng ban tự làm thì trưởng BTC duyệt
    for t in tasks.values():
        if t.get("lead") and t["owner"] and norm(t["owner"]) == norm(t["lead"]) and head and norm(head) != norm(t["owner"]):
            t["lead"] = head

    # ---- Ngưỡng tải
    if members:
        for m in members:
            limit = max_load
            m["limit"] = limit
            m["state"] = "Quá tải" if m["pts"] > limit else ("Nhàn" if m["pts"] < avg * 0.5 * m["cap"] else "Ổn")
            if m["pts"] > limit:
                errors.append(f"{m['name']} quá tải: {m['pts']:g} điểm > ngưỡng {limit:g}. Chuyển bớt việc hoặc thêm người hỗ trợ.")
            # số việc song song tối đa
            days = {}
            for tid in m["tasks"]:
                t = tasks[tid]
                d = t["start"]
                while d <= t["due"]:
                    days[d] = days.get(d, 0) + 1
                    d += timedelta(days=1)
            m["peak"] = max(days.values()) if days else 0
            if m["peak"] > args.max_parallel:
                peak_day = max(days, key=days.get)
                warns.append(f"{m['name']}: {m['peak']} việc chạy cùng lúc (ngày {fmt(peak_day)}), vượt {args.max_parallel}.")

    # ---- Xuất
    lines = []
    lines.append(f"**Ngày sự kiện:** {fmt(event)} ({WEEKDAY[event.weekday()]}) | **Ngày lập:** {fmt(today)} "
                 f"({label(today, event)}) | **Số việc:** {len(tasks)}"
                 + (f" | **Thành viên:** {len(members)}" if members else ""))
    lines.append("")
    if max_load is not None:
        lines.append(f"Ngưỡng tải: {max_load:g} điểm/người (điểm việc: 1 nhẹ, 2 vừa, 3 nặng)")
        lines.append("")
    lines.append("### Bảng phân công và deadline ngược")
    lines.append("")
    hdr = ["Mã", "Việc", "Ban", "Phụ trách (R)", "Phối hợp (C)", "Duyệt (A)", "Bắt đầu", "Hạn chót", "Mốc",
           "Phụ thuộc", "Điểm tải", "Dự phòng (ngày)", "Ghi chú"]
    lines.append("| " + " | ".join(hdr) + " |")
    lines.append("|" + "---|" * len(hdr))
    csv_rows = [hdr + ["Thứ (hạn)", "Kết quả cần có", "Trạng thái"]]
    for tid in sorted(order, key=lambda k: (tasks[k]["due"], tasks[k]["start"], k)):
        t = tasks[tid]
        status = t["status"]
        note = "; ".join(([status] if status else []) + (["ĐƯỜNG GĂNG"] if tid in crit else []) + t["notes"])
        owner = t["owner"] or "CHƯA CÓ"
        row = [tid, t["name"], t["ban"], owner, t["coop"] or "-", t.get("lead") or "-", fmt(t["start"]),
               fmt(t["due"]), label(t["due"], event), ", ".join(t["deps"]) or "-", f"{t['pts']:g}", str(t["slack"]),
               note or "-"]
        lines.append("| " + " | ".join(c.replace("|", "/") for c in row) + " |")
        csv_rows.append(row + [WEEKDAY[t["due"].weekday()], t["out"], status or "Đúng tiến độ"])
    lines.append("")
    lines.append("### Đường găng")
    lines.append("")
    if path:
        lines.append(" → ".join(f"{k} ({label(tasks[k]['due'], event)})" for k in path))
        lines.append("")
        if min_slack >= 0:
            lines.append(f"Dự phòng nhỏ nhất: {min_slack} ngày. Việc trên đường găng trễ quá {min_slack} ngày là "
                         "kéo lùi tiến độ chung; trưởng BTC theo dõi hằng ngày.")
        else:
            lines.append(f"Dự phòng nhỏ nhất: {min_slack} ngày - kế hoạch đang KHÔNG KỊP theo mốc gốc. Các việc trên "
                         "đường găng đã được xếp lại theo ngày sớm nhất; cần rút gọn việc, làm song song hoặc thêm người.")
        if tight:
            lines.append("")
            lines.append("Việc sát hạn khác (dự phòng ≤ " + str(min_slack + 2) + " ngày): "
                         + ", ".join(f"{k} ({tasks[k]['slack']} ngày)" for k in tight) + ".")
    lines.append("")
    if members:
        lines.append("### Cân tải thành viên")
        lines.append("")
        lines.append("| Thành viên | Ban | Vai trò | Số việc | Điểm tải | Ngưỡng | Việc song song tối đa | Lịch bận | Đánh giá |")
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for m in sorted(members, key=lambda m: (bans.index(m["ban"]) if m["ban"] in bans else 99, not m["lead"], m["name"])):
            busy = "; ".join(f"{a.strftime('%d/%m')}-{b.strftime('%d/%m')}" if a != b else a.strftime('%d/%m') for a, b in m["busy"]) or "-"
            lines.append(f"| {m['name']} | {m['ban']} | {m['role'] or 'Thành viên'} | {len(m['tasks'])} | {m['pts']:g} | "
                         f"{m['limit']:g} | {m['peak']} | {busy} | {m['state']} |")
        lines.append("")
    if late or urgent or warns or errors:
        lines.append("### Cảnh báo")
        lines.append("")
        for tid in late:
            t = tasks[tid]
            lines.append(f"- {tid} {t['status']}: hạn gốc {fmt(t.get('orig_due', t['due']))}, xếp lại "
                         f"{fmt(t['start'])} - {fmt(t['due'])} (trễ {-t['slack']} ngày).")
        if urgent:
            lines.append(f"- Việc phải bắt đầu ngay (ngày bắt đầu lý tưởng đã qua): {', '.join(urgent)}.")
        for w in warns:
            lines.append(f"- {w}")
        for e in errors:
            lines.append(f"- LỖI: {e}")
        lines.append("")
    md = "\n".join(lines)

    if args.output:
        Path(args.output).write_text(md + "\n", encoding="utf-8")
        print(f"Đã ghi bảng Markdown: {args.output}")
    else:
        print(md)
    if args.csv:
        with open(args.csv, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(csv_rows)
        print(f"Đã ghi CSV (mở bằng Google Sheets: Tệp > Nhập): {args.csv}")

    print(f"\nTóm tắt: {len(tasks)} việc, đường găng {len(path)} việc, dự phòng nhỏ nhất {min_slack} ngày, "
          f"{len(late)} việc quá hạn/không kịp, {len(urgent)} việc gấp, {len(warns)} cảnh báo, {len(errors)} lỗi.")
    for e in errors:
        print("LỖI:", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
