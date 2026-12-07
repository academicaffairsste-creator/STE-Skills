#!/usr/bin/env python3
"""Kiểm tra bản nhận xét đánh giá (markdown) theo mẫu assets/mau-nhan-xet.md.

Một file có thể chứa 1 hoặc nhiều nhận xét; mỗi nhận xét bắt đầu bằng dòng
"# Nhận xét đánh giá ...: Họ tên". Có thể truyền nhiều file một lúc (mỗi người 1 file).

Kiểm tra từng nhận xét:
 1. Đủ 6 mục bắt buộc; không còn chỗ trống {...} của mẫu.
 2. Có bảng KPI (cột % đạt) và dòng "Điểm KPI có trọng số".
 3. Đúng 3 điểm mạnh, mỗi điểm có Tình huống / Hành vi / Tác động và có số liệu
    (hoặc dấu [CẦN BỔ SUNG ...] để quản lý bổ sung).
 4. Đúng 2 điểm cần cải thiện, mỗi điểm có Hành vi quan sát được / Tác động /
    Gợi ý hành động / Hỗ trợ từ quản lý.
 5. Mục tiêu kỳ tới: ít nhất 2 dòng, mỗi dòng có số đo được và hạn (dd/mm/yyyy, mm/yyyy, Quý N/yyyy).
 6. Có mức xếp loại do quản lý đề xuất; khác mức gợi ý theo KPI thì phải ghi lý do điều chỉnh.
 7. Từ ngữ: LỖI nếu phán xét tính cách / nhắc đặc điểm cá nhân được bảo vệ (tuổi, giới, gia đình,
    thai sản, tôn giáo, quê quán, ngoại hình...); CẢNH BÁO nếu dùng từ chung chung hoặc mang màu giới
    ("nhiệt tình", "dễ thương", "khéo léo"...) hay tuyệt đối hoá ("luôn luôn", "không bao giờ").
 8. Có dấu [CẦN BỔ SUNG] thì mục 6 không được ghi "Không có". Với --final: còn dấu này là LỖI.
 9. Độ dài 350-1500 từ (đếm theo tiếng) (CẢNH BÁO nếu lệch). Ví dụ điểm mạnh dồn vào 2 tháng cuối kỳ: CẢNH BÁO thiên kiến gần.

Kiểm tra chéo khi có nhiều nhận xét (hoặc truyền --kpi):
10. Bảo mật: nhận xét của người này nhắc họ tên đầy đủ hoặc "anh/chị/em + tên" của người khác -> LỖI.
11. Nhất quán: 2 người điểm KPI chênh không quá 3 điểm nhưng khác mức đề xuất, hoặc độ dài lệch quá 40%,
    hoặc "giọng" (số từ khen mạnh / từ tiêu cực) lệch rõ -> CẢNH BÁO để quản lý rà lại.
12. --kpi (và --scale): đối chiếu điểm KPI ghi trong nhận xét với điểm tính lại từ bảng KPI (lệch > 0,5 -> LỖI).

Cách dùng:
    python check_review.py nhan_xet.md [nhan_xet_2.md ...] [--kpi kpi.csv] [--scale thang.csv] [--final]
Mã thoát: 0 = ĐẠT, 1 = có LỖI.
"""
import argparse
import re
import sys
from pathlib import Path

REQUIRED = ["Tóm tắt kết quả", "Điểm mạnh", "Điểm cần cải thiện", "Mục tiêu kỳ tới",
            "Xếp loại đề xuất", "Cần quản lý bổ sung"]
MARKER = "[CẦN BỔ SUNG"
# Phán xét tính cách / nhãn dán con người -> LỖI
PERSONALITY = ["lười", "lười biếng", "lười nhác", "không có năng lực", "kém năng lực", "bất tài", "kém cỏi",
               "vô dụng", "ngu", "đần", "chậm hiểu", "tính cách", "tính khí", "thái độ tệ", "thái độ không tốt",
               "vô trách nhiệm", "ích kỷ", "đanh đá", "nóng tính", "cứng đầu", "bảo thủ", "hay cãi", "chảnh",
               "ba phải", "lươn lẹo", "không hợp với nghề", "không có tố chất", "hết thuốc chữa", "ẻo lả",
               "đỏng đảnh", "ủy mị", "uỷ mị", "yếu đuối"]
# Đặc điểm cá nhân được bảo vệ / đời tư -> LỖI
PROTECTED = ["tuổi tác", "lớn tuổi", "nhiều tuổi", "tuổi cao", "già", "trẻ người", "còn trẻ", "trẻ tuổi",
             "giới tính", "phụ nữ", "đàn ông", "đàn bà", "con gái", "con trai", "là nữ", "là nam",
             "mang thai", "có bầu", "bầu bì", "thai sản", "sinh con", "con nhỏ", "con còn nhỏ", "nuôi con",
             "lập gia đình", "chưa chồng", "chưa vợ", "kết hôn", "ly hôn", "hoàn cảnh gia đình", "chuyện gia đình",
             "vợ con", "chồng con", "tôn giáo", "theo đạo", "dân tộc", "quê", "người miền", "vùng miền",
             "ngoại hình", "xinh", "đẹp trai", "béo", "mập", "gầy", "khuyết tật", "bệnh tật", "ốm yếu",
             "xu hướng tính dục", "đồng tính", "đảng phái"]
# Từ chung chung / mang màu giới -> CẢNH BÁO
VAGUE = ["nhiệt tình", "chăm chỉ", "ngoan", "hiền", "dễ thương", "dễ mến", "khéo léo", "năng nổ", "nhanh nhẹn",
         "cá tính", "mạnh mẽ", "quyết liệt", "hung hăng", "cảm xúc", "nhạy cảm", "nói nhiều", "thiên tài",
         "có tố chất", "sáng dạ", "rất được việc", "tuyệt vời", "hoàn hảo"]
ABSOLUTE = ["luôn luôn", "không bao giờ", "lúc nào cũng", "chưa bao giờ"]
POSITIVE = ["xuất sắc", "vượt trội", "nổi bật", "ấn tượng", "rất tốt", "đáng ghi nhận", "dẫn đầu"]
NEGATIVE = ["yếu", "kém", "hạn chế", "thiếu sót", "chậm", "không đạt", "chưa đạt", "đáng lo"]
DUE_RE = re.compile(r"\b(\d{1,2}/\d{1,2}/\d{4}|\d{1,2}/\d{4}|[Qq]uý\s*[1-4IV]+\s*/\s*\d{4})\b")
PRONOUNS = ["anh", "chị", "em", "bạn", "cô", "chú"]


def wb(word):
    return re.compile(rf"(?<![\w]){re.escape(word)}(?![\w])", re.I)


def section(text, title):
    m = re.search(rf"^##\s+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def blocks(sec_text, title):
    return re.findall(rf"^###\s+{re.escape(title)}[^\n]*\n(.*?)(?=^###\s|\Z)", sec_text, re.S | re.M)


def field(block, name):
    m = re.search(rf"^\s*[-*]\s*\*\*{re.escape(name)}[^*]*:\*\*\s*(.*)$", block, re.M)
    return m.group(1).strip() if m else None


def split_reviews(text):
    parts = re.split(r"(?m)^(?=# [^\n]*Nhận xét)", text)
    out = []
    for p in parts:
        m = re.match(r"# [^\n]*Nhận xét[^\n]*?:\s*(.+)", p)
        if m:
            out.append((m.group(1).strip(), p))
    return out


def pct_value(s):
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*%", s or "")
    return float(m.group(1).replace(",", ".")) if m else None


def check_one(name, text, final):
    errors, warnings = [], []
    info = {"name": name, "words": len(re.findall(r"\w+", text))}
    for t in REQUIRED:
        if not re.search(rf"^##\s+[^\n]*{re.escape(t)}", text, re.M):
            errors.append(f"Thiếu mục: {t}")
    left = re.findall(r"\{[^{}\n]{1,80}\}", text)
    if left:
        errors.append(f"Còn {len(left)} chỗ trống của mẫu, ví dụ {left[0]}")

    s1 = section(text, "Tóm tắt kết quả")
    if "% đạt" not in s1:
        errors.append("Mục Tóm tắt kết quả chưa có bảng KPI (cột % đạt).")
    m = re.search(r"Điểm KPI có trọng số:\*\*\s*([^\n]+)", text)
    info["score"] = pct_value(m.group(1)) if m else None
    if info["score"] is None:
        errors.append("Thiếu 'Điểm KPI có trọng số' dạng số %.")

    st = blocks(section(text, "Điểm mạnh"), "Điểm mạnh")
    if len(st) != 3:
        errors.append(f"Cần đúng 3 điểm mạnh, đang có {len(st)}.")
    months = []
    for i, b in enumerate(st, 1):
        for f in ("Tình huống", "Hành vi", "Tác động"):
            v = field(b, f)
            if not v:
                errors.append(f"Điểm mạnh {i}: thiếu '{f}'.")
        if not re.search(r"\d", field(b, "Tác động") or "") and MARKER not in b:
            errors.append(f"Điểm mạnh {i}: phần Tác động chưa có số liệu (hoặc đánh dấu {MARKER}: ...]).")
        sit = field(b, "Tình huống") or ""
        months += [int(x) for x in re.findall(r"[Tt]háng\s*(\d{1,2})", sit)]
        months += [int(x) for x in re.findall(r"\b\d{1,2}/(\d{1,2})/\d{4}\b", sit)]
        months += [int(x) for x in re.findall(r"\bT(\d{1,2})\b", sit)]
    months = [x for x in months if 1 <= x <= 12]
    if len(months) >= 3 and min(months) >= 11:
        warnings.append("Các ví dụ điểm mạnh đều ở 2 tháng cuối kỳ - kiểm tra thiên kiến gần (recency).")
    if st and not months:
        warnings.append("Các ví dụ điểm mạnh chưa ghi thời điểm (tháng) - nên ghi để người đọc kiểm chứng.")

    im = blocks(section(text, "Điểm cần cải thiện"), "Điểm cần cải thiện")
    if len(im) != 2:
        errors.append(f"Cần đúng 2 điểm cần cải thiện, đang có {len(im)}.")
    for i, b in enumerate(im, 1):
        for f in ("Hành vi quan sát được", "Tác động", "Gợi ý hành động", "Hỗ trợ từ quản lý"):
            if not field(b, f):
                errors.append(f"Điểm cần cải thiện {i}: thiếu '{f}'.")

    goals = [l for l in section(text, "Mục tiêu kỳ tới").splitlines()
             if l.strip().startswith("|") and not re.match(r"^\|\s*[-:#]", l.strip()) and "Mục tiêu" not in l]
    if len(goals) < 2:
        errors.append(f"Mục tiêu kỳ tới cần ít nhất 2 dòng, đang có {len(goals)}.")
    for g in goals:
        cells = [c.strip() for c in g.strip().strip("|").split("|")]
        label = cells[1][:40] if len(cells) > 1 else g[:40]
        if len(cells) > 2 and not re.search(r"\d", cells[2]):
            errors.append(f"Mục tiêu '{label}': chỉ số đo chưa có con số.")
        if not DUE_RE.search(g):
            errors.append(f"Mục tiêu '{label}': chưa có hạn (dd/mm/yyyy, mm/yyyy hoặc Quý N/yyyy).")

    s5 = section(text, "Xếp loại đề xuất")
    goi_y = re.search(r"Mức gợi ý theo KPI:\*\*\s*([^\n(]+)", s5)
    de_xuat = re.search(r"Mức quản lý đề xuất:\*\*\s*([^\n]+)", s5)
    dieu_chinh = re.search(r"Điều chỉnh ngoài KPI:\*\*\s*([^\n]+)", s5)
    info["rating"] = de_xuat.group(1).strip() if de_xuat else ""
    if not info["rating"]:
        errors.append("Chưa có 'Mức quản lý đề xuất'.")
    elif goi_y and goi_y.group(1).strip().lower() not in info["rating"].lower():
        if not dieu_chinh or dieu_chinh.group(1).strip().lower().startswith("không có"):
            errors.append(f"Mức đề xuất '{info['rating']}' khác mức gợi ý '{goi_y.group(1).strip()}' nhưng chưa ghi lý do điều chỉnh.")

    low = text.lower()
    for w in PERSONALITY:
        if wb(w).search(low):
            errors.append(f"Từ phán xét tính cách: '{w}' - thay bằng hành vi cụ thể, có thời điểm và số liệu.")
    for w in PROTECTED:
        if wb(w).search(low):
            errors.append(f"Nhắc đặc điểm cá nhân/đời tư: '{w}' - xoá; nếu là thời gian nghỉ thì ghi 'nghỉ theo chế độ'.")
    for w in VAGUE:
        if wb(w).search(low):
            warnings.append(f"Từ chung chung/mang màu giới: '{w}' - nên thay bằng hành vi và kết quả cụ thể.")
    for w in ABSOLUTE:
        if wb(w).search(low):
            warnings.append(f"Từ tuyệt đối hoá: '{w}' - nêu số lần/thời điểm thay vì khái quát.")

    n_marker = text.count(MARKER)
    info["markers"] = n_marker
    if n_marker:
        s6 = section(text, "Cần quản lý bổ sung").strip()
        if not s6 or s6.lstrip("- ").lower().startswith("không có"):
            errors.append(f"Có {n_marker} chỗ {MARKER}] nhưng mục 6 'Cần quản lý bổ sung' đang trống.")
        (errors if final else warnings).append(f"Còn {n_marker} chỗ {MARKER}] chờ quản lý cung cấp bằng chứng.")
    if info["words"] < 350:
        warnings.append(f"Nhận xét ngắn ({info['words']} từ) - kiểm tra đã đủ ví dụ chưa.")
    elif info["words"] > 1500:
        warnings.append(f"Nhận xét dài ({info['words']} từ) - nên rút gọn để người đọc nắm ý chính.")
    pos = sum(len(wb(w).findall(low)) for w in POSITIVE)
    neg = sum(len(wb(w).findall(low)) for w in NEGATIVE)
    info["tone"] = (pos - neg) / max(info["words"], 1) * 1000
    info["text"] = text
    return errors, warnings, info


def given_name(full):
    return full.split()[-1] if full.split() else full


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", help="File nhận xét .md")
    ap.add_argument("--kpi", help="Bảng KPI gốc để đối chiếu điểm và danh sách tên")
    ap.add_argument("--scale", help="Thang xếp loại (đi kèm --kpi)")
    ap.add_argument("--sheet", help="Sheet của file KPI .xlsx")
    ap.add_argument("--final", action="store_true", help="Bản cuối: còn [CẦN BỔ SUNG] là lỗi")
    args = ap.parse_args()

    reviews = []
    for f in args.files:
        text = Path(f).read_text(encoding="utf-8-sig")
        found = split_reviews(text)
        if not found:
            print(f"LỖI [{f}]: không tìm thấy dòng tiêu đề '# Nhận xét đánh giá ...: Họ tên'.")
            sys.exit(1)
        reviews += found

    roster = {n for n, _ in reviews}
    kpi_people = None
    if args.kpi:
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import kpi_score
        header, rows = kpi_score.read_rows(args.kpi, args.sheet)
        kpi_people, _ = kpi_score.compute(header, rows, 150)
        if kpi_people:
            roster |= {p["ho_ten"] for p in kpi_people.values()}

    total_err, infos = 0, []
    for name, text in reviews:
        errors, warnings, info = check_one(name, text, args.final)
        low = text.lower()
        for other in roster:
            if other == name:
                continue
            if wb(other.lower()).search(low):
                errors.append(f"Bảo mật: nhắc họ tên người khác '{other}' - không đưa dữ liệu người khác vào nhận xét.")
            elif given_name(other) != given_name(name):
                for pr in PRONOUNS:
                    if wb(f"{pr} {given_name(other).lower()}").search(low):
                        errors.append(f"Bảo mật: nhắc '{pr} {given_name(other)}' (có thể là đồng nghiệp) - ẩn tên hoặc ghi 'một thành viên trong nhóm'.")
                        break
        if kpi_people:
            match = [p for p in kpi_people.values() if p["ho_ten"] == name]
            if not match:
                warnings.append("Không tìm thấy tên này trong bảng KPI - kiểm tra chính tả họ tên.")
            elif info["score"] is not None and match[0]["score"] is not None and abs(match[0]["score"] - info["score"]) > 0.5:
                errors.append(f"Điểm KPI ghi {info['score']:.1f}% khác điểm tính từ bảng KPI {match[0]['score']:.1f}%.")
        status = "ĐẠT" if not errors else "CHƯA ĐẠT"
        print(f"== {name}: {status} ({len(errors)} lỗi, {len(warnings)} cảnh báo, {info['words']} từ)")
        for e in errors:
            print("   LỖI:", e)
        for w in warnings:
            print("   CẢNH BÁO:", w)
        total_err += len(errors)
        infos.append(info)

    if len(infos) > 1:
        print("\n== Kiểm tra nhất quán giữa các nhân viên")
        found = False
        for i in range(len(infos)):
            for j in range(i + 1, len(infos)):
                a, b = infos[i], infos[j]
                if a["score"] is None or b["score"] is None or abs(a["score"] - b["score"]) > 3:
                    continue
                notes = []
                if a["rating"].lower() != b["rating"].lower():
                    notes.append(f"khác mức đề xuất ({a['rating']} / {b['rating']})")
                if max(a["words"], b["words"]) > 1.4 * min(a["words"], b["words"]):
                    notes.append(f"độ dài lệch ({a['words']} / {b['words']} từ)")
                if abs(a["tone"] - b["tone"]) > 6:
                    notes.append("giọng khen/chê lệch rõ")
                if notes:
                    found = True
                    print(f"   CẢNH BÁO: {a['name']} ({a['score']:.1f}%) và {b['name']} ({b['score']:.1f}%): " + "; ".join(notes))
        if not found:
            print("   Không thấy lệch đáng kể giữa những người có điểm KPI gần nhau.")

    print(f"\nKết quả: {'ĐẠT' if not total_err else f'CHƯA ĐẠT ({total_err} lỗi)'} - {len(infos)} nhận xét")
    sys.exit(1 if total_err else 0)


if __name__ == "__main__":
    main()
