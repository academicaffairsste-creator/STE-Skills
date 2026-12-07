#!/usr/bin/env python3
"""Tính kết quả KPI cho cả nhóm và tạo khung nhận xét từng người.

Đầu vào: bảng KPI dạng "dài" (mỗi dòng = 1 chỉ tiêu của 1 người), file .csv hoặc .xlsx.
Cột nhận diện theo tên (không phân biệt hoa thường, có dấu hay không):
    Mã NV | Họ tên | Chức danh | Phòng ban | Chỉ tiêu | Đơn vị | Chiều | Trọng số | Kế hoạch | Thực tế
- "Chiều": "Cao hơn tốt" (mặc định) hoặc "Thấp hơn tốt" (tỷ lệ lỗi, thời gian xử lý, chi phí...).
- "Trọng số": % (tổng mỗi người nên = 100). Bỏ trống = chia đều.
- Số kiểu Việt Nam (1.250.000 ; 95,5 ; 98%) đều đọc được.

Tính:
- % đạt từng chỉ tiêu: Cao hơn tốt = Thực tế / Kế hoạch; Thấp hơn tốt = Kế hoạch / Thực tế.
  Áp trần (mặc định 150%) để 1 chỉ tiêu vượt quá nhiều không che các chỉ tiêu khác.
- Điểm KPI có trọng số = tổng(trọng số x % đạt đã áp trần) / tổng trọng số.
- Mức gợi ý theo thang (file --scale CSV có cột Mức, Từ (%), Mô tả; không có thì dùng thang ví dụ).

Đầu ra:
- In bảng tổng hợp ra màn hình (kèm cảnh báo dữ liệu).
- --md FILE: bảng tổng hợp hiệu chuẩn cả nhóm (markdown).
- --outdir THƯ_MỤC: mỗi người 1 file khung nhận xét (điền sẵn phần KPI từ assets/mau-nhan-xet.md).

Cách dùng:
    python kpi_score.py kpi.xlsx [--sheet KPI] [--scale thang.csv] [--cap 150]
                        [--ky "01/01/2026 - 31/12/2026"] [--nguoi-danh-gia "Nguyễn Văn A"]
                        [--md tong_hop.md] [--outdir khung/]
Mã thoát: 0 = tính xong, không có lỗi dữ liệu; 1 = có lỗi dữ liệu (thiếu cột, số không đọc được...).
"""
import argparse
import csv
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

ALIASES = {
    "ma_nv": ["ma nv", "ma nhan vien", "ma", "msnv", "id"],
    "ho_ten": ["ho ten", "ho va ten", "nhan vien", "ten nhan vien", "ten"],
    "chuc_danh": ["chuc danh", "vi tri", "chuc vu"],
    "phong_ban": ["phong ban", "bo phan", "phong"],
    "chi_tieu": ["chi tieu", "kpi", "ten kpi", "ten chi tieu", "noi dung"],
    "don_vi": ["don vi", "dvt", "don vi tinh"],
    "chieu": ["chieu", "loai", "huong", "chieu danh gia"],
    "trong_so": ["trong so", "trong so (%)", "trong so %", "ty trong"],
    "ke_hoach": ["ke hoach", "chi tieu giao", "muc tieu", "target", "kh"],
    "thuc_te": ["thuc te", "ket qua", "thuc hien", "actual", "tt"],
}
REQUIRED = ["ho_ten", "chi_tieu", "ke_hoach", "thuc_te"]
DEFAULT_SCALE = [  # (mức, từ %, mô tả) - THANG VÍ DỤ, thay bằng thang của công ty
    ("Xuất sắc", 110.0, "Vượt rõ rệt hầu hết chỉ tiêu"),
    ("Tốt", 100.0, "Đạt đầy đủ chỉ tiêu"),
    ("Đạt", 90.0, "Đạt phần lớn chỉ tiêu"),
    ("Cần cải thiện", 75.0, "Chưa đạt nhiều chỉ tiêu quan trọng"),
    ("Không đạt", 0.0, "Kết quả thấp so với chỉ tiêu"),
]


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "")).replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s.strip().lower())


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", norm(s)).strip("-") or "nhan-vien"


def parse_num(v):
    """Đọc số kiểu VN/quốc tế. Trả về float hoặc None."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(" ", "").replace(" ", "").replace("%", "")
    s = re.sub(r"[^\d.,\-]", "", s)
    if not s or s in "-.,":
        return None
    if "." in s and "," in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "." in s:
        parts = s.split(".")
        if len(parts) > 2 or (len(parts) == 2 and len(parts[1]) == 3):
            s = s.replace(".", "")
    elif "," in s:
        parts = s.split(",")
        s = s.replace(",", "") if len(parts) > 2 else s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def fmt_num(x):
    if x is None:
        return ""
    if abs(x - round(x)) < 1e-9:
        return f"{int(round(x)):,}".replace(",", ".")
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".").rstrip("0").rstrip(",")


def fmt_pct(x):
    return f"{x:.1f}%".replace(".", ",")


def read_rows(path, sheet=None):
    path = Path(path)
    if path.suffix.lower() in (".xlsx", ".xlsm"):
        try:
            import openpyxl
        except ImportError:
            sys.exit("Cần cài openpyxl để đọc .xlsx: pip install openpyxl (hoặc lưu file thành CSV UTF-8)")
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
    else:
        raw = path.read_bytes()
        for enc in ("utf-8-sig", "cp1258", "cp1252"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        dialect = csv.Sniffer().sniff(text.splitlines()[0], delimiters=",;\t")
        rows = list(csv.reader(text.splitlines(), dialect))
    rows = [r for r in rows if any(c not in (None, "") for c in r)]
    if not rows:
        sys.exit("File KPI trống.")
    return rows[0], rows[1:]


def map_columns(header):
    idx = {}
    normed = [norm(h) for h in header]
    for key, names in ALIASES.items():
        for i, h in enumerate(normed):
            if h in names and i not in idx.values():
                idx[key] = i
                break
    return idx


def load_scale(path):
    if not path:
        return DEFAULT_SCALE, "thang ví dụ mặc định (cần thay bằng thang của công ty)"
    header, rows = read_rows(path)
    h = [norm(x) for x in header]
    try:
        i_name = next(i for i, x in enumerate(h) if x in ("muc", "xep loai", "hang", "muc xep loai"))
        i_from = next(i for i, x in enumerate(h) if x.startswith("tu"))
    except StopIteration:
        sys.exit("File thang cần cột 'Mức' và 'Từ (%)'.")
    i_desc = next((i for i, x in enumerate(h) if x.startswith("mo ta")), None)
    scale = []
    for r in rows:
        lo = parse_num(r[i_from])
        if r[i_name] and lo is not None:
            scale.append((str(r[i_name]).strip(), lo, str(r[i_desc]).strip() if i_desc is not None and r[i_desc] else ""))
    scale.sort(key=lambda x: -x[1])
    return scale, Path(path).name


def rate(score, scale):
    for name, lo, _ in scale:
        if score >= lo:
            return name
    return scale[-1][0]


def compute(header, rows, cap):
    idx = map_columns(header)
    errors, people = [], {}
    missing = [k for k in REQUIRED if k not in idx]
    if missing:
        return None, [f"Thiếu cột bắt buộc: {', '.join(missing)}. Cột đang có: {header}"]
    get = lambda r, k: (r[idx[k]] if k in idx and idx[k] < len(r) else None)
    for n, r in enumerate(rows, 2):
        name = str(get(r, "ho_ten") or "").strip()
        if not name:
            errors.append(f"Dòng {n}: thiếu họ tên.")
            continue
        key = str(get(r, "ma_nv") or "").strip() or name
        p = people.setdefault(key, {"ma_nv": str(get(r, "ma_nv") or "").strip(), "ho_ten": name,
                                    "chuc_danh": str(get(r, "chuc_danh") or "").strip(),
                                    "phong_ban": str(get(r, "phong_ban") or "").strip(),
                                    "kpis": [], "warnings": []})
        if p["ho_ten"] != name:
            errors.append(f"Dòng {n}: mã {key} đang gắn với 2 tên '{p['ho_ten']}' và '{name}' (nguy cơ trộn dữ liệu).")
        kh, tt = parse_num(get(r, "ke_hoach")), parse_num(get(r, "thuc_te"))
        ten_ct = str(get(r, "chi_tieu") or "").strip() or f"Chỉ tiêu dòng {n}"
        lower_better = norm(get(r, "chieu")).startswith(("thap", "giam", "-", "nguoc"))
        w = parse_num(get(r, "trong_so"))
        k = {"ten": ten_ct, "don_vi": str(get(r, "don_vi") or "").strip(), "kh": kh, "tt": tt,
             "w": w, "lower": lower_better, "pct": None}
        if kh is None or tt is None:
            p["warnings"].append(f"'{ten_ct}': thiếu kế hoạch hoặc thực tế - không tính.")
        elif lower_better:
            k["pct"] = cap if tt == 0 else min(kh / tt * 100, cap)
        elif kh == 0:
            p["warnings"].append(f"'{ten_ct}': kế hoạch = 0, không tính được % đạt.")
        else:
            raw = tt / kh * 100
            k["pct"] = min(raw, cap)
            if raw > cap:
                p["warnings"].append(f"'{ten_ct}': đạt {fmt_pct(raw)}, đã áp trần {cap:.0f}%.")
        p["kpis"].append(k)
    for p in people.values():
        valid = [k for k in p["kpis"] if k["pct"] is not None]
        ws = [k["w"] for k in valid]
        if valid and all(w is None for w in ws):
            for k in valid:
                k["w"] = 100 / len(valid)
            p["warnings"].append("Không có trọng số - đã chia đều.")
        elif any(w is None for w in ws):
            p["warnings"].append("Một số chỉ tiêu thiếu trọng số - tính là 0.")
            for k in valid:
                k["w"] = k["w"] or 0
        total_w = sum(k["w"] for k in valid)
        all_w = sum((k["w"] or 0) for k in p["kpis"])
        if p["kpis"] and abs(all_w - 100) > 0.5 and not any("chia đều" in w for w in p["warnings"]):
            p["warnings"].append(f"Tổng trọng số = {fmt_num(all_w)}% (khác 100%) - đã quy đổi theo tỷ lệ.")
        p["score"] = sum(k["w"] * k["pct"] for k in valid) / total_w if total_w else None
        if p["score"] is None:
            errors.append(f"{p['ho_ten']}: không tính được điểm KPI.")
    return people, errors


def kpi_table(p):
    lines = ["| Chỉ tiêu | Trọng số | Kế hoạch | Thực tế | % đạt |", "|---|---|---|---|---|"]
    for k in p["kpis"]:
        unit = "" if not k["don_vi"] else (k["don_vi"] if k["don_vi"] == "%" else f" {k['don_vi']}")
        name = k["ten"] + (" (thấp hơn là tốt)" if k["lower"] else "")
        pct = fmt_pct(k["pct"]) if k["pct"] is not None else "Chưa tính"
        lines.append(f"| {name} | {fmt_num(k['w'] or 0)}% | {fmt_num(k['kh'])}{unit} | {fmt_num(k['tt'])}{unit} | {pct} |")
    return "\n".join(lines)


def fill_template(tpl, p, scale, scale_name, args):
    valid = [k for k in p["kpis"] if k["pct"] is not None]
    best = max(valid, key=lambda k: k["pct"]) if valid else None
    below = [f"{k['ten']} ({fmt_pct(k['pct'])})" for k in valid if k["pct"] < 100]
    values = {
        "ho_ten": p["ho_ten"], "ma_nv": p["ma_nv"] or "Không có",
        "chuc_danh": p["chuc_danh"] or "Chưa rõ", "phong_ban": p["phong_ban"] or "Chưa rõ",
        "ky_danh_gia": args.ky or "{ky_danh_gia}", "nguoi_danh_gia": args.nguoi_danh_gia or "{nguoi_danh_gia}",
        "ngay_lap": date.today().strftime("%d/%m/%Y"),
        "bang_kpi": kpi_table(p),
        "diem_kpi": fmt_pct(p["score"]) if p["score"] is not None else "Chưa tính",
        "chi_tieu_noi_bat": f"{best['ten']} ({fmt_pct(best['pct'])})" if best and best["pct"] >= 100
                            else "Không có (chưa có chỉ tiêu đạt 100%)",
        "chi_tieu_chua_dat": "; ".join(below) if below else "Không có",
        "muc_goi_y": rate(p["score"], scale) if p["score"] is not None else "Chưa tính",
        "ten_thang": scale_name,
    }
    out = tpl
    for k, v in values.items():
        out = out.replace("{" + k + "}", v)
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kpi", help="File KPI .csv hoặc .xlsx (dạng dài)")
    ap.add_argument("--sheet", help="Tên sheet (xlsx), mặc định sheet đầu")
    ap.add_argument("--scale", help="File thang xếp loại CSV/XLSX: Mức, Từ (%%), Mô tả")
    ap.add_argument("--cap", type=float, default=150, help="Trần %% đạt mỗi chỉ tiêu (mặc định 150)")
    ap.add_argument("--ky", help='Kỳ đánh giá, ví dụ "01/01/2026 - 31/12/2026"')
    ap.add_argument("--nguoi-danh-gia", help="Họ tên người đánh giá")
    ap.add_argument("--md", help="Ghi bảng tổng hợp hiệu chuẩn ra file markdown")
    ap.add_argument("--outdir", help="Thư mục tạo khung nhận xét từng người")
    ap.add_argument("--template", default=str(Path(__file__).resolve().parent.parent / "assets" / "mau-nhan-xet.md"))
    args = ap.parse_args()

    header, rows = read_rows(args.kpi, args.sheet)
    scale, scale_name = load_scale(args.scale)
    people, errors = compute(header, rows, args.cap)
    if people is None:
        for e in errors:
            print("LỖI:", e)
        sys.exit(1)

    plist = sorted(people.values(), key=lambda p: -(p["score"] or -1))
    print(f"Thang: {scale_name} | Trần % đạt: {args.cap:.0f}% | Số người: {len(plist)}\n")
    print(f"{'Mã':<8} {'Họ tên':<26} {'Số CT':>5} {'Điểm KPI':>9}  Mức gợi ý")
    for p in plist:
        sc = fmt_pct(p["score"]) if p["score"] is not None else "-"
        print(f"{p['ma_nv']:<8} {p['ho_ten']:<26} {len(p['kpis']):>5} {sc:>9}  {rate(p['score'], scale) if p['score'] is not None else '-'}")
    for p in plist:
        for w in p["warnings"]:
            print(f"CẢNH BÁO [{p['ho_ten']}]: {w}")

    if args.md:
        dist = {}
        for p in plist:
            if p["score"] is not None:
                dist[rate(p["score"], scale)] = dist.get(rate(p["score"], scale), 0) + 1
        md = ["# Bảng tổng hợp KPI và xếp loại gợi ý", "",
              f"- **Kỳ đánh giá:** {args.ky or 'Chưa rõ'}",
              f"- **Thang xếp loại:** {scale_name}",
              f"- **Trần % đạt mỗi chỉ tiêu:** {args.cap:.0f}%", "",
              "## Kết quả từng người", "",
              "| # | Mã NV | Họ tên | Chức danh | Điểm KPI | Mức gợi ý | Chỉ tiêu thấp nhất | Ghi chú dữ liệu |",
              "|---|---|---|---|---|---|---|---|"]
        for i, p in enumerate(plist, 1):
            valid = [k for k in p["kpis"] if k["pct"] is not None]
            low = min(valid, key=lambda k: k["pct"]) if valid else None
            md.append(f"| {i} | {p['ma_nv']} | {p['ho_ten']} | {p['chuc_danh']} | "
                      f"{fmt_pct(p['score']) if p['score'] is not None else '-'} | "
                      f"{rate(p['score'], scale) if p['score'] is not None else '-'} | "
                      f"{low['ten'] + ' (' + fmt_pct(low['pct']) + ')' if low else '-'} | "
                      f"{'; '.join(p['warnings']) or 'Không có'} |")
        md += ["", "## Phân bố mức gợi ý", "", "| Mức | Số người | Tỷ lệ |", "|---|---|---|"]
        for name, _, _ in scale:
            c = dist.get(name, 0)
            md.append(f"| {name} | {c} | {fmt_pct(c / len(plist) * 100) if plist else '-'} |")
        md += ["", "Mức gợi ý chỉ tính từ KPI. Quản lý quyết định mức cuối cùng và ghi rõ căn cứ nếu khác mức gợi ý."]
        Path(args.md).parent.mkdir(parents=True, exist_ok=True)
        Path(args.md).write_text("\n".join(md) + "\n", encoding="utf-8")
        print(f"\nĐã ghi bảng tổng hợp: {args.md}")

    if args.outdir:
        tpl_path = Path(args.template)
        if not tpl_path.exists():
            sys.exit(f"Không thấy mẫu: {tpl_path}")
        tpl = tpl_path.read_text(encoding="utf-8")
        out = Path(args.outdir)
        out.mkdir(parents=True, exist_ok=True)
        for p in plist:
            f = out / f"{slug(p['ma_nv']) + '_' if p['ma_nv'] else ''}{slug(p['ho_ten'])}.md"
            f.write_text(fill_template(tpl, p, scale, scale_name, args), encoding="utf-8")
        print(f"Đã tạo {len(plist)} khung nhận xét trong: {out}")

    for e in errors:
        print("LỖI:", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
