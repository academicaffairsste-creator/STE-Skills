#!/usr/bin/env python3
"""Chuyển ghi chú cuộc gọi (markdown theo mẫu) thành file CSV/XLSX để nhập vào CRM.

Mỗi cuộc gọi = 1 dòng. Trước khi xuất, chạy lại các kiểm tra của check_call_notes.py;
có LỖI thì không xuất (trừ khi --force) để tránh nhập dữ liệu sai vào CRM.

Bộ cột:
  --profile chuan       cột tiếng Việt chuẩn (mặc định) - dùng cho Google Sheets, Excel, và các CRM
                        cho phép ghép cột khi nhập (chọn cột tương ứng ở bước ghép cột)
  --profile hubspot     tên cột tiếng Anh gần với thuộc tính mặc định thường gặp của HubSpot
  --profile salesforce  tên cột tiếng Anh gần với trường Lead thường gặp của Salesforce (Rating: Hot/Warm/Cold)
Tên cột chỉ là gợi ý để công cụ nhập tự ghép; luôn kiểm tra lại ở bước ghép cột của CRM.

Ngân sách: "150 triệu", "1,2 tỷ", "25.000.000 VNĐ" được đổi thành số ở cột Ngân sách (VNĐ);
khoảng "80-100 triệu" lấy mức thấp và giữ nguyên chữ ở cột ghi chú.

Cách dùng:
    python notes_to_crm.py ghi_chu.md [ghi_chu_2.md ...] -o crm.csv [--xlsx crm.xlsx]
                           [--profile chuan|hubspot|salesforce] [--iso-date] [--force]
Mã thoát: 0 = đã xuất, 1 = dữ liệu có lỗi (không xuất).
"""
import argparse
import csv
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_call_notes as ccn  # noqa: E402

COLUMNS = ["Ngày gọi", "Giờ gọi", "Sales phụ trách", "Công ty", "Xưng hô", "Người liên hệ", "Họ", "Tên",
           "Chức danh", "Điện thoại", "Email", "Ngành / Quy mô", "Nguồn khách", "Sản phẩm quan tâm", "Nhu cầu",
           "Ngân sách (VNĐ)", "Ngân sách (ghi chú)", "Người quyết định & quy trình", "Thời điểm mua dự kiến",
           "Đối thủ", "Phản đối / Lo ngại", "Mức tiềm năng", "Lý do xếp mức", "Bước tiếp theo",
           "Hạn bước tiếp theo", "Người làm bước tiếp theo", "Các việc khác", "Câu hỏi lần sau", "Tóm tắt",
           "Cần xác nhận"]
REQUIRED = ["Ngày gọi", "Công ty", "Mức tiềm năng", "Bước tiếp theo", "Hạn bước tiếp theo",
            "Người làm bước tiếp theo", "Tóm tắt"]
PROFILES = {  # chỉ đổi tên những cột chắc chắn khớp trường mặc định; cột khác giữ tiếng Việt để ghép tay
    "hubspot": {"Công ty": "Company Name", "Tên": "First Name", "Họ": "Last Name", "Chức danh": "Job Title",
                "Điện thoại": "Phone Number", "Email": "Email", "Ngân sách (VNĐ)": "Amount",
                "Bước tiếp theo": "Next Step"},
    "salesforce": {"Công ty": "Company", "Tên": "First Name", "Họ": "Last Name", "Chức danh": "Title",
                   "Điện thoại": "Phone", "Email": "Email", "Mức tiềm năng": "Rating",
                   "Tóm tắt": "Description"},
}
LEVEL_EN = {"Nóng": "Hot", "Ấm": "Warm", "Lạnh": "Cold"}
HONORIFICS = ["anh", "chị", "cô", "chú", "bác", "ông", "bà", "em", "bạn", "mr", "ms", "mrs"]


def _num(txt):
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", txt):
        return float(txt.replace(".", ""))
    return float(txt.replace(".", "").replace(",", ".")) if "," in txt else float(txt)


def parse_money(s):
    """Trả về (số VNĐ dạng chuỗi hoặc '', ghi chú gốc). Khoảng giá: lấy mức thấp."""
    s0 = (s or "").strip()
    if not s0 or ccn.is_missing(s0):
        return "", s0
    units = {"tỷ": 1e9, "tỉ": 1e9, "triệu": 1e6, "tr": 1e6, "củ": 1e6, "nghìn": 1e3, "ngàn": 1e3, "k": 1e3}
    pat = re.compile(r"(\d+(?:[.,]\d+)*)\s*(tỷ|tỉ|triệu|tr|củ|nghìn|ngàn|k)?(?!\w)")
    found = list(pat.finditer(s0.lower()))
    if not found:
        return "", s0
    num, unit = found[0].group(1), found[0].group(2) or ""
    if not unit and len(found) > 1 and found[1].group(2):
        between = s0.lower()[found[0].end():found[1].start()]
        if re.fullmatch(r"\s*(-|–|đến|tới)\s*", between):  # khoảng "80 - 100 triệu"
            unit = found[1].group(2)
    try:
        return str(int(round(_num(num) * units.get(unit, 1)))), s0
    except ValueError:
        return "", s0


def split_contact(s):
    """'Chị Trần Thị Hồng - Trưởng phòng Nhân sự' -> (xưng hô, họ tên, họ, tên, chức danh)."""
    parts = re.split(r"\s+[-–]\s+", (s or "").strip(), maxsplit=1)
    name = parts[0].strip()
    title = parts[1].strip() if len(parts) > 1 else ""
    if title.lower().startswith("chưa rõ"):
        title = ""
    words = name.split()
    xh = ""
    if words and words[0].lower() in HONORIFICS:
        xh, words = words[0].capitalize(), words[1:]
    full = " ".join(words)
    ho = " ".join(words[:-1]) if len(words) > 1 else ""
    ten = words[-1] if words else ""
    return xh, full, ho, ten, title


def split_phone_email(s):
    if ccn.is_missing(s):
        return "", ""
    emails = re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", s or "")
    phones = re.findall(r"(?:\+84|0)[\d .]{8,14}\d", s or "")
    phones = [re.sub(r"\D", "", p) for p in phones]
    phones = ["0" + p[2:] if p.startswith("84") else p for p in phones]
    return "; ".join(phones), "; ".join(emails)


def fmt_date(d, iso):
    return d.strftime("%Y-%m-%d") if iso else d.strftime("%d/%m/%Y")


def to_row(call, iso):
    f = call["fields"]
    cdt = ccn.call_datetime(call)
    xh, full, ho, ten, title = split_contact(f.get("Người liên hệ", ""))
    phone, email = split_phone_email(f.get("Điện thoại / Email", ""))
    money, money_note = parse_money(f.get("Ngân sách", ""))
    lvl_raw = f.get("Mức độ tiềm năng", "")
    lvl = call.get("level") or ""
    reason = re.sub(rf"^{lvl}\s*[-–:]\s*", "", lvl_raw) if lvl else lvl_raw
    steps = sorted(call["steps"], key=lambda s: (s.get("date") is None, s.get("date") or cdt))
    first = steps[0] if steps else {"viec": "", "han": "", "nguoi": "", "date": None}
    others = "; ".join(f"{s['viec']} (hạn {s['han']}, {s['nguoi']})" for s in steps[1:]) or "Không có"
    company = re.sub(r"\s+-\s+.*$", "", f.get("Công ty", "")).strip() or call["title"]
    return {
        "Ngày gọi": fmt_date(cdt, iso) if cdt else "", "Giờ gọi": cdt.strftime("%H:%M") if cdt else "",
        "Sales phụ trách": f.get("Sales phụ trách", ""), "Công ty": company, "Xưng hô": xh,
        "Người liên hệ": full, "Họ": ho, "Tên": ten, "Chức danh": title, "Điện thoại": phone, "Email": email,
        "Ngành / Quy mô": f.get("Ngành / Quy mô", ""), "Nguồn khách": f.get("Nguồn khách", ""),
        "Sản phẩm quan tâm": f.get("Sản phẩm quan tâm", ""), "Nhu cầu": f.get("Nhu cầu / Vấn đề", ""),
        "Ngân sách (VNĐ)": money, "Ngân sách (ghi chú)": money_note,
        "Người quyết định & quy trình": f.get("Người quyết định & quy trình", ""),
        "Thời điểm mua dự kiến": f.get("Thời điểm dự kiến mua", ""), "Đối thủ": f.get("Đối thủ đang cân nhắc", ""),
        "Phản đối / Lo ngại": f.get("Phản đối / Lo ngại", ""), "Mức tiềm năng": lvl, "Lý do xếp mức": reason,
        "Bước tiếp theo": first["viec"],
        "Hạn bước tiếp theo": fmt_date(first["date"], iso) if first.get("date") else first["han"],
        "Người làm bước tiếp theo": first["nguoi"], "Các việc khác": others,
        "Câu hỏi lần sau": f.get("Câu hỏi lần sau", ""), "Tóm tắt": f.get("Tóm tắt 1 câu", ""),
        "Cần xác nhận": f.get("Cần xác nhận", ""),
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", help="File ghi chú .md theo mẫu")
    ap.add_argument("-o", "--output", default="crm_import.csv", help="File CSV đầu ra (UTF-8 có BOM, mở được bằng Excel)")
    ap.add_argument("--xlsx", help="Xuất thêm file .xlsx")
    ap.add_argument("--profile", choices=["chuan", "hubspot", "salesforce"], default="chuan")
    ap.add_argument("--iso-date", action="store_true", help="Ghi ngày dạng yyyy-mm-dd (một số CRM yêu cầu)")
    ap.add_argument("--force", action="store_true", help="Vẫn xuất khi còn lỗi (không khuyến nghị)")
    args = ap.parse_args()

    calls = []
    for fp in args.files:
        calls += ccn.parse_notes(Path(fp).read_text(encoding="utf-8-sig"))
    if not calls:
        print("LỖI: không thấy cuộc gọi nào ('## Cuộc gọi N: ...').")
        sys.exit(1)

    n_err, rows = 0, []
    for c in calls:
        errors, _ = ccn.check_call(c)
        row = to_row(c, args.iso_date)
        for col in REQUIRED:
            if not row[col]:
                errors.append(f"Cột bắt buộc '{col}' trống.")
        for e in errors:
            print(f"LỖI [Cuộc gọi {c['no']}: {c['title']}]: {e}")
        n_err += len(errors)
        rows.append(row)
    if n_err and not args.force:
        print(f"\nCó {n_err} lỗi - chưa xuất file. Sửa ghi chú rồi chạy lại (hoặc --force).")
        sys.exit(1)

    rename = PROFILES.get(args.profile, {})
    header = [rename.get(c, c) for c in COLUMNS]
    out_rows = []
    for r in rows:
        vals = dict(r)
        if args.profile == "salesforce" and not vals["Họ"]:
            vals["Họ"], vals["Tên"] = vals["Tên"], ""  # Last Name là trường bắt buộc
        if args.profile == "salesforce":
            vals["Mức tiềm năng"] = LEVEL_EN.get(vals["Mức tiềm năng"], vals["Mức tiềm năng"])
        out_rows.append([vals[c] for c in COLUMNS])

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(out_rows)
    print(f"Đã xuất {len(rows)} dòng: {args.output} (bộ cột: {args.profile})")

    if args.xlsx:
        try:
            import openpyxl
            from openpyxl.styles import Font, PatternFill
        except ImportError:
            print("CẢNH BÁO: chưa cài openpyxl, bỏ qua xuất .xlsx (pip install openpyxl).")
        else:
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Cuoc goi"
            ws.append(header)
            for r in out_rows:
                ws.append([int(v) if h in ("Ngân sách (VNĐ)", "Amount") and v else v for h, v in zip(header, r)])
            for cell in ws[1]:
                cell.font = Font(bold=True)
                cell.fill = PatternFill("solid", fgColor="DDE7F0")
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            for col in ws.columns:
                width = max(len(str(c.value or "")) for c in col)
                ws.column_dimensions[col[0].column_letter].width = min(max(10, width + 2), 50)
            Path(args.xlsx).parent.mkdir(parents=True, exist_ok=True)
            wb.save(args.xlsx)
            print(f"Đã xuất: {args.xlsx}")
    sys.exit(0)


if __name__ == "__main__":
    main()
