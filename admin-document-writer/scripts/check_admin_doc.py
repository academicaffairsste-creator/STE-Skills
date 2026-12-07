#!/usr/bin/env python3
"""Kiểm tra thể thức văn bản hành chính trước khi phát hành (tham khảo Nghị định 30/2020/NĐ-CP).

Kiểm tra file dữ liệu (.json hoặc .md có frontmatter - cùng định dạng với build_admin_docx.py):
 1. Đủ thành phần thể thức: tên cơ quan, số - ký hiệu, địa danh, ngày, tên loại, trích yếu,
    nội dung, chức vụ + họ tên người ký, nơi nhận.
 2. Số - ký hiệu đúng mẫu: số < 10 có số 0 phía trước; ký hiệu "TÊN_LOẠI-CƠ_QUAN[-ĐƠN_VỊ]"
    khớp loại văn bản (TB, QĐ, TTr, GM, BB, KH...); công văn KHÔNG có chữ viết tắt tên loại.
 3. Ngày ban hành hợp lệ, đúng dạng dd/mm/yyyy (ngày, tháng có 2 chữ số).
 4. Nơi nhận có dòng cuối "Lưu: VT...".
 5. Riêng từng loại: quyết định có căn cứ + "Điều 1"; công văn, tờ trình có "Kính gửi";
    giấy mời có thời gian + địa điểm; biên bản có chữ ký 2 bên.
 6. Không còn chỗ trống {…}; họ tên người ký không kèm học hàm, học vị; quyền hạn ký hợp lệ.
 7. Thứ trong tuần ghi kèm ngày (ví dụ "thứ Bảy, ngày 06/02/2027") phải đúng lịch.

Tuỳ chọn --docx: kiểm tra thêm file Word đã dựng (bảng phần đầu 2 cột, Quốc hiệu, Tiêu ngữ,
dòng ngày tháng đúng quy tắc số 0, "Nơi nhận:", "Lưu: VT", phông Times New Roman).

Cách dùng:
    python check_admin_doc.py du_lieu.json [--docx van_ban.docx] [--hom-nay 05/01/2027]
Thoát với mã 0 nếu đạt, 1 nếu có lỗi.
"""
import argparse
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_admin_docx import QUOC_HIEU, TIEU_NGU, TEN_LOAI, load_data  # noqa: E402

ABBR = {  # chữ viết tắt tên loại văn bản hành chính thường dùng
    "NQ": "Nghị quyết", "QĐ": "Quyết định", "CT": "Chỉ thị", "QC": "Quy chế", "QyĐ": "Quy định",
    "TC": "Thông cáo", "TB": "Thông báo", "HD": "Hướng dẫn", "CTr": "Chương trình", "KH": "Kế hoạch",
    "PA": "Phương án", "ĐA": "Đề án", "DA": "Dự án", "BC": "Báo cáo", "BB": "Biên bản", "TTr": "Tờ trình",
    "HĐ": "Hợp đồng", "CĐ": "Công điện", "GN": "Bản ghi nhớ", "TTh": "Bản thỏa thuận", "GUQ": "Giấy ủy quyền",
    "GM": "Giấy mời", "GGT": "Giấy giới thiệu", "GNP": "Giấy nghỉ phép", "PG": "Phiếu gửi", "PC": "Phiếu chuyển",
    "PB": "Phiếu báo",
}
WEEKDAYS = ["thứ hai", "thứ ba", "thứ tư", "thứ năm", "thứ sáu", "thứ bảy", "chủ nhật"]
WEEKDAY_SHOW = ["thứ Hai", "thứ Ba", "thứ Tư", "thứ Năm", "thứ Sáu", "thứ Bảy", "Chủ nhật"]
DEGREE_RE = re.compile(r"^(GS|PGS|TS|ThS|KS|CN|BS|LS|TSKH)\.?\s", re.I)
VALID_AUTH = re.compile(r"^(KT|TL|TUQ|TM|Q)\.\s")
DATE_STR = re.compile(r"^\d{2}/\d{2}/\d{4}$")


def check_data(d: dict, today: datetime):
    E, W = [], []
    loai = d.get("loai", "khac")
    if loai not in TEN_LOAI:
        E.append(f"loai '{loai}' không hợp lệ (dùng: {', '.join(TEN_LOAI)})")
    # 1. thành phần bắt buộc
    need = {"co_quan": "Tên cơ quan, tổ chức ban hành", "ky_hieu": "Ký hiệu văn bản",
            "dia_danh": "Địa danh ban hành", "ngay": "Ngày ban hành", "trich_yeu": "Trích yếu nội dung",
            "chuc_vu": "Chức vụ người ký", "nguoi_ky": "Họ tên người ký"}
    for k, label in need.items():
        if not str(d.get(k) or "").strip():
            E.append(f"Thiếu thành phần thể thức: {label} ('{k}')")
    if loai == "khac" and not d.get("ten_loai"):
        E.append("loai = khac thì phải ghi 'ten_loai' (ví dụ QUY CHẾ, BÁO CÁO)")
    if not d.get("noi_dung"):
        E.append("Thiếu nội dung văn bản ('noi_dung' hoặc phần thân file .md)")
    if not str(d.get("so") or "").strip():
        W.append("Chưa có số văn bản - để trống cho văn thư cấp số khi đăng ký phát hành.")

    # 2. số - ký hiệu
    so = str(d.get("so") or "").strip()
    if so:
        if not so.isdigit():
            E.append(f"Số văn bản '{so}' phải là chữ số Ả Rập")
        elif int(so) < 10 and len(so) != 2:
            E.append(f"Số văn bản '{so}' nhỏ hơn 10 phải có số 0 phía trước (ví dụ 05)")
    kh = str(d.get("ky_hieu") or "").strip()
    if kh:
        parts = kh.split("-")
        if any(not p or " " in p for p in parts):
            E.append(f"Ký hiệu '{kh}' sai mẫu: các nhóm chữ viết tắt nối bằng gạch nối, không có dấu cách")
        expected = TEN_LOAI.get(loai, ("", ""))[1]
        if loai == "cong-van":
            if parts[0] in ABBR:
                E.append(f"Công văn không ghi chữ viết tắt tên loại; ký hiệu '{kh}' đang bắt đầu bằng '{parts[0]}' ({ABBR[parts[0]]})")
            if len(parts) < 2:
                W.append("Ký hiệu công văn nên gồm 'CƠ_QUAN-ĐƠN_VỊ_SOẠN_THẢO' (ví dụ MP-HCNS)")
        elif expected:
            if parts[0] != expected:
                E.append(f"Ký hiệu '{kh}' phải bắt đầu bằng '{expected}' cho loại {TEN_LOAI[loai][0].capitalize()}")
            if len(parts) < 2:
                E.append(f"Ký hiệu '{kh}' thiếu chữ viết tắt tên cơ quan (mẫu {expected}-XYZ)")
        elif parts[0] not in ABBR:
            W.append(f"Không nhận ra chữ viết tắt tên loại '{parts[0]}' - kiểm tra bảng viết tắt")

    # 3. ngày
    ngay = str(d.get("ngay") or "").strip()
    if ngay:
        if not DATE_STR.match(ngay):
            E.append(f"Ngày '{ngay}' phải viết dd/mm/yyyy (ví dụ 05/01/2027)")
        else:
            try:
                dt = datetime.strptime(ngay, "%d/%m/%Y")
                if dt > today + timedelta(days=365) or dt < today - timedelta(days=365):
                    W.append(f"Ngày ban hành {ngay} cách hôm nay hơn 1 năm - kiểm tra lại năm")
            except ValueError:
                E.append(f"Ngày '{ngay}' không tồn tại trên lịch")

    # 4. nơi nhận
    nn = [str(x).strip().lstrip("- ").strip() for x in d.get("noi_nhan", []) if str(x).strip()]
    if not nn:
        E.append("Thiếu Nơi nhận")
    else:
        if not re.match(r"^Lưu:\s*VT\b", nn[-1]):
            E.append(f"Dòng cuối Nơi nhận phải là 'Lưu: VT, ...' (đang là '{nn[-1]}')")
        if loai in ("cong-van", "to-trinh") and d.get("kinh_gui") and not nn[0].lower().startswith("như trên"):
            W.append("Công văn/tờ trình có 'Kính gửi' thì dòng đầu Nơi nhận thường là 'Như trên;'")

    # 5. riêng từng loại
    body = "\n".join(str(x) for x in d.get("noi_dung", []))
    if loai == "quyet-dinh":
        if not d.get("can_cu"):
            E.append("Quyết định phải có phần căn cứ ban hành ('can_cu')")
        else:
            cc = [str(x).strip() for x in d["can_cu"]]
            for x in cc[:-1]:
                if not x.endswith(";"):
                    W.append(f"Căn cứ nên kết thúc bằng dấu chấm phẩy: '{x[:50]}...'")
            if not cc[-1].endswith("."):
                W.append("Căn cứ cuối cùng nên kết thúc bằng dấu chấm")
        if not d.get("tham_quyen"):
            E.append("Quyết định phải có dòng thẩm quyền ban hành ('tham_quyen', ví dụ GIÁM ĐỐC CÔNG TY ...)")
        if not re.search(r"^Điều 1\.", body, re.M):
            E.append("Quyết định phải trình bày theo Điều (thiếu 'Điều 1.')")
        if not re.search(r"hiệu lực", body):
            E.append("Quyết định thiếu điều khoản hiệu lực ('có hiệu lực kể từ ngày ...')")
        if not re.search(r"chịu trách nhiệm thi hành|thi hành Quyết định", body):
            W.append("Quyết định nên có điều khoản tổ chức thi hành (ai chịu trách nhiệm thi hành)")
    if loai in ("cong-van", "to-trinh") and not d.get("kinh_gui"):
        E.append("Công văn/tờ trình phải có 'Kính gửi'")
    if loai == "giay-moi":
        for kw in ("Thời gian", "Địa điểm"):
            if kw.lower() not in body.lower():
                E.append(f"Giấy mời thiếu '{kw}'")
    if loai == "bien-ban":
        if not isinstance(d.get("ky_trai"), dict) or not d["ky_trai"].get("nguoi_ky"):
            E.append("Biên bản phải có chữ ký 2 bên: thêm 'ky_trai' (thư ký/người ghi biên bản)")
        if not re.search(r"kết thúc", body, re.I):
            W.append("Biên bản nên ghi thời điểm kết thúc cuộc họp/làm việc")
    if loai == "ke-hoach" and not re.search(r"(mục đích|yêu cầu)", body, re.I):
        W.append("Kế hoạch nên có phần Mục đích, yêu cầu")

    # 6. chỗ trống, người ký
    all_text = " ".join(str(v) for v in d.values())
    left = re.findall(r"\{[^{}\n]{1,60}\}", all_text)
    if left:
        E.append(f"Còn {len(left)} chỗ trống chưa điền, ví dụ: {left[0]}")
    if re.search(r"\.{4,}|…", all_text):
        W.append("Còn dấu '....' / '…' - kiểm tra có phải chỗ trống chưa điền không")
    ten = str(d.get("nguoi_ky") or "")
    if DEGREE_RE.match(ten):
        E.append(f"Họ tên người ký '{ten}' không ghi kèm học hàm, học vị")
    qh = str(d.get("quyen_han_ky") or "").strip()
    if qh and not VALID_AUTH.match(qh):
        E.append(f"Quyền hạn ký '{qh}' không hợp lệ (dùng KT., TL., TUQ., TM., Q.)")

    # 7. thứ - ngày
    for m in re.finditer(r"(thứ\s+(?:hai|ba|tư|năm|sáu|bảy)|chủ\s+nhật)[\s,()]*(?:ngày\s+)?(\d{1,2}/\d{1,2}/\d{4})",
                         all_text, re.I):
        name = re.sub(r"\s+", " ", m.group(1).lower())
        try:
            dt = datetime.strptime(m.group(2), "%d/%m/%Y")
        except ValueError:
            E.append(f"Ngày '{m.group(2)}' không tồn tại")
            continue
        if name != WEEKDAYS[dt.weekday()]:
            E.append(f"Sai thứ: '{m.group(0).strip()}' - ngày {m.group(2)} là {WEEKDAY_SHOW[dt.weekday()]}")
    return E, W


def check_docx(path: str):
    from docx import Document
    E = []
    doc = Document(path)
    if not doc.tables:
        return ["Docx: không có bảng phần đầu (2 cột cơ quan | Quốc hiệu)"]
    head = doc.tables[0]
    if len(head.columns) != 2:
        E.append("Docx: bảng phần đầu phải có 2 cột")
    right = "\n".join(p.text for p in head.cell(0, 1).paragraphs)
    if QUOC_HIEU not in right or TIEU_NGU not in right:
        E.append("Docx: cột phải phần đầu thiếu Quốc hiệu hoặc Tiêu ngữ")
    left = "\n".join(p.text for p in head.cell(1, 0).paragraphs)
    if not re.search(r"Số:\s*\S*/\S+", left):
        E.append("Docx: cột trái thiếu dòng 'Số: .../...'")
    date_txt = "\n".join(p.text for p in head.cell(1, 1).paragraphs)
    m = re.search(r"ngày (\d+) tháng (\d+) năm (\d{4})", date_txt)
    if m:
        dd, mm = m.group(1), m.group(2)
        if int(dd) < 10 and len(dd) != 2:
            E.append(f"Docx: ngày '{dd}' nhỏ hơn 10 phải có số 0 phía trước")
        if int(mm) <= 2 and len(mm) != 2:
            E.append(f"Docx: tháng {mm} phải viết 0{mm}")
        if int(mm) > 2 and mm.startswith("0"):
            E.append(f"Docx: tháng {mm} không thêm số 0 (chỉ tháng 1, 2 có số 0)")
    full = "\n".join(p.text for p in doc.paragraphs)
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                full += "\n" + "\n".join(p.text for p in c.paragraphs)
    if "Nơi nhận:" not in full:
        E.append("Docx: thiếu 'Nơi nhận:'")
    if not re.search(r"Lưu:\s*VT", full):
        E.append("Docx: thiếu 'Lưu: VT'")
    fonts = set()
    for p in doc.paragraphs:
        fonts.update(r.font.name for r in p.runs if r.font.name)
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    fonts.update(r.font.name for r in p.runs if r.font.name)
    if fonts - {"Times New Roman"}:
        E.append(f"Docx: có phông khác Times New Roman: {fonts - {'Times New Roman'}}")
    return E


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="File dữ liệu .json hoặc .md có frontmatter")
    ap.add_argument("--docx", help="File .docx đã dựng để kiểm tra bố cục")
    ap.add_argument("--hom-nay", help="Ngày tham chiếu dd/mm/yyyy (mặc định: hôm nay)")
    args = ap.parse_args()
    today = datetime.strptime(args.hom_nay, "%d/%m/%Y") if args.hom_nay else datetime.now()
    try:
        data = load_data(args.input)
    except Exception as e:  # noqa: BLE001
        print("LỖI đọc dữ liệu:", e)
        sys.exit(1)
    errors, warnings = check_data(data, today)
    if args.docx:
        errors += check_docx(args.docx)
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
