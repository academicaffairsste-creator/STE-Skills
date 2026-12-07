#!/usr/bin/env python3
"""Kiểm tra quy trình xử lý khiếu nại (markdown) theo mẫu assets/quy-trinh-khieu-nai-template.md.

Kiểm tra:
 1. Đủ các mục bắt buộc; không còn chỗ trống {...} của mẫu.
 2. Bảng RACI: mỗi hoạt động có đúng 1 chữ A và ít nhất 1 chữ R.
 3. Bảng phân loại mức độ: có ít nhất 3 mức P1, P2, P3...; mỗi mức có phản hồi đầu,
    thời hạn giải quyết, người chịu trách nhiệm, điều kiện leo thang.
 4. SLA đọc được (phút / giờ / giờ làm việc / ngày / ngày làm việc / tuần), phản hồi đầu
    ngắn hơn thời hạn giải quyết, và mức thấp hơn không được có SLA ngắn hơn mức cao hơn.
 5. Bảng các bước: mỗi bước có người làm, thời gian tối đa, kết quả đầu ra.
 6. Mọi vai trò ở bảng mức độ, bảng các bước, ma trận leo thang, bảng đền bù đều có trong bảng RACI.
 7. Ma trận leo thang: mỗi dòng có điều kiện và người nhận; khuyến nghị đủ 4 loại kích hoạt.
 8. Hạn mức đền bù tăng dần theo cấp.
 9. Có sơ đồ Mermaid; có đủ 7 mẫu phản hồi theo giai đoạn, mỗi mẫu có nội dung.
10. KPI: mỗi chỉ số có chỉ tiêu chứa con số.
11. Nếu còn "Chưa rõ" / "Chưa xác định" thì mục Cần xác nhận không được là "Không có".

Quy đổi thời gian để so sánh (gần đúng): 1 giờ làm việc = 1 giờ; 1 ngày = 1 ngày làm việc = 24 giờ;
1 tuần = 168 giờ.

Cách dùng:
    python check_complaint_process.py quy_trinh.md
Thoát với mã 0 nếu đạt, 1 nếu có lỗi.
"""
import argparse
import re
import sys
from pathlib import Path

REQUIRED = [
    "Mục đích",
    "Phạm vi",
    "Định nghĩa",
    "Nguyên tắc",
    "RACI",
    "Kênh tiếp nhận",
    "Phân loại mức độ",
    "Các bước xử lý",
    "Ma trận leo thang",
    "Quyền hạn đền bù",
    "Sơ đồ",
    "Mẫu phản hồi",
    "Đóng ticket và khảo sát",
    "Phân tích nguyên nhân gốc",
    "KPI",
    "Biểu mẫu",
    "Lịch sử phiên bản",
    "Cần xác nhận",
]
RESPONSE_STAGES = [
    "Xác nhận tiếp nhận",
    "Cập nhật tiến độ",
    "Đề xuất giải pháp",
    "Từ chối",
    "Xin lỗi",
    "Đóng ticket",
    "Khảo sát",
]
ESC_TYPES = ["thời gian", "mức độ", "yêu cầu khách", "số tiền"]
EMPTY = {"", "-", "?", "...", "…", "không có", "chưa có"}
UNCERTAIN = ("Chưa rõ", "Chưa xác định")
UNIT_HOURS = [
    (r"phút", 1 / 60),
    (r"giờ\s+làm\s+việc|giờ\s+lv|gio\s+lam\s+viec", 1),
    (r"giờ|tiếng|h\b", 1),
    (r"ngày\s+làm\s+việc|ngày\s+lv", 24),
    (r"ngày", 24),
    (r"tuần", 168),
]


def heading_section(text, title, level_max=3):
    """Nội dung từ tiêu đề chứa `title` tới tiêu đề kế tiếp cùng cấp hoặc cao hơn."""
    m = re.search(rf"^(#{{1,{level_max}}})\s+[^\n]*{re.escape(title)}[^\n]*\n", text, re.M | re.I)
    if not m:
        return ""
    lvl = len(m.group(1))
    rest = text[m.end():]
    end = re.search(rf"^#{{1,{lvl}}}\s", rest, re.M)
    return rest[: end.start()] if end else rest


def tables(block):
    """Trả về danh sách bảng (header, rows) trong một khối markdown."""
    out, cur = [], []
    for line in block.splitlines() + [""]:
        if line.strip().startswith("|"):
            cur.append(line.strip())
        elif cur:
            if len(cur) >= 2:
                header = [c.strip() for c in cur[0].strip("|").split("|")]
                rows = [[c.strip() for c in r.strip("|").split("|")] for r in cur[2:]]
                out.append((header, rows))
            cur = []
    return out


def col(header, *names):
    for i, h in enumerate(header):
        hl = h.lower()
        if any(n.lower() in hl for n in names):
            return i
    return None


def cell(row, i):
    return row[i].strip() if i is not None and i < len(row) else ""


def is_empty(v):
    return v.strip().lower().strip(".") in EMPTY


def to_hours(text):
    t = text.lower().replace(",", ".")
    m = re.search(r"(\d+(?:\.\d+)?)\s*(phút|giờ\s+làm\s+việc|giờ\s+lv|giờ|tiếng|h\b|ngày\s+làm\s+việc|ngày\s+lv|ngày|tuần)", t)
    if not m:
        if re.search(r"ngay lập tức|tức thì", t):
            return 0.0
        return None
    num, unit = float(m.group(1)), m.group(2)
    for pat, factor in UNIT_HOURS:
        if re.fullmatch(pat, unit) or re.match(pat, unit):
            return num * factor
    return None


def to_vnd(text):
    t = text.lower()
    if re.search(r"không giới hạn|theo quyết định|^trên|\btrên\b", t):
        return float("inf")
    m = re.search(r"(\d[\d.\s]*(?:,\d+)?)\s*(triệu|tr\b|nghìn|ngàn|k\b|đ|vnđ|vnd|đồng)?", t)
    if not m:
        return None
    raw, unit = m.group(1).strip(), (m.group(2) or "")
    if unit in ("triệu", "tr") or unit.startswith("tr"):
        num = float(raw.replace(".", "").replace(" ", "").replace(",", ".")) if "," in raw else float(raw.replace(" ", ""))
        return num * 1_000_000
    num = float(raw.replace(".", "").replace(" ", "").replace(",", "."))
    if unit in ("nghìn", "ngàn", "k"):
        num *= 1000
    return num


def split_roles(v):
    v = re.sub(r"\(.*?\)", "", v)
    parts = re.split(r"\s*(?:/|,|;|\+|\bvà\b|\bhoặc\b)\s*", v)
    return [p.strip(" .") for p in parts if p.strip(" .") and not is_empty(p)]


def role_known(role, raci_roles):
    r = role.lower()
    return any(r in x.lower() or x.lower() in r for x in raci_roles)


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Kiểm tra quy trình xử lý khiếu nại khách hàng (markdown).")
    ap.add_argument("file", help="File markdown quy trình cần kiểm tra")
    args = ap.parse_args()
    text = Path(args.file).read_text(encoding="utf-8")
    errors, warnings = [], []

    # 1. Mục bắt buộc + chỗ trống
    for title in REQUIRED:
        if not re.search(rf"^#+[^\n]*{re.escape(title)}", text, re.M | re.I):
            errors.append(f"Thiếu mục bắt buộc: {title}")
    no_code = re.sub(r"```.*?```", "", text, flags=re.S)  # nút quyết định Mermaid dùng {...}
    leftovers = re.findall(r"\{[^{}\n]{1,80}\}", no_code)
    if re.search(r"```mermaid\s*\n\s*\{[^{}\n]*\}\s*\n```", text):
        leftovers.append("{sơ_đồ_mermaid}")
    if leftovers:
        errors.append(f"Còn {len(leftovers)} chỗ trống của mẫu chưa điền, ví dụ: {leftovers[0]}")

    # 2. RACI
    raci_roles = []
    t = tables(heading_section(text, "RACI"))
    if not t:
        errors.append("Mục RACI không có bảng.")
    else:
        header, rows = t[0]
        raci_roles = [h for h in header[1:] if h]
        if len(raci_roles) < 2:
            errors.append("Bảng RACI cần ít nhất 2 vai trò.")
        for r in rows:
            codes = [c.upper().replace(" ", "") for c in r[1:]]
            n_a = sum(c.count("A") for c in codes)
            n_r = sum(c.count("R") for c in codes)
            if n_a != 1:
                errors.append(f"RACI '{cell(r, 0)}': có {n_a} chữ A (phải đúng 1 người chịu trách nhiệm cuối cùng).")
            if n_r < 1:
                errors.append(f"RACI '{cell(r, 0)}': chưa có ai thực hiện (R).")

    def check_roles(where, value):
        if not raci_roles:
            return
        for role in split_roles(value):
            if not role_known(role, raci_roles):
                errors.append(f"{where}: vai trò '{role}' không có trong bảng RACI.")

    # 3-4. Bảng phân loại mức độ và SLA
    t = tables(heading_section(text, "Phân loại mức độ"))
    if not t:
        errors.append("Mục Phân loại mức độ không có bảng.")
    else:
        header, rows = t[0]
        i_lv, i_fr = col(header, "mức"), col(header, "phản hồi đầu")
        i_res, i_own = col(header, "thời hạn giải quyết", "giải quyết"), col(header, "chịu trách nhiệm", "người nhận")
        i_esc = col(header, "leo thang")
        missing = [n for n, i in (("Phản hồi đầu", i_fr), ("Thời hạn giải quyết", i_res),
                                  ("Người chịu trách nhiệm", i_own), ("Điều kiện leo thang", i_esc)) if i is None]
        if missing:
            errors.append("Bảng phân loại thiếu cột: " + ", ".join(missing))
        else:
            levels = []
            for r in rows:
                name = cell(r, i_lv) or "?"
                m = re.match(r"\s*P\s*(\d)", name, re.I)
                if not m:
                    errors.append(f"Mức '{name}': tên mức phải bắt đầu bằng P1, P2...")
                    continue
                for label, i in (("phản hồi đầu", i_fr), ("thời hạn giải quyết", i_res),
                                 ("người chịu trách nhiệm", i_own), ("điều kiện leo thang", i_esc)):
                    if is_empty(cell(r, i)):
                        errors.append(f"Mức {name}: chưa có {label}.")
                fr, res = to_hours(cell(r, i_fr)), to_hours(cell(r, i_res))
                if fr is None and not is_empty(cell(r, i_fr)):
                    errors.append(f"Mức {name}: không đọc được thời gian phản hồi đầu '{cell(r, i_fr)}' (ghi dạng '30 phút', '4 giờ làm việc', '2 ngày làm việc').")
                if res is None and not is_empty(cell(r, i_res)):
                    errors.append(f"Mức {name}: không đọc được thời hạn giải quyết '{cell(r, i_res)}'.")
                if fr is not None and res is not None and fr >= res:
                    errors.append(f"Mức {name}: phản hồi đầu ({cell(r, i_fr)}) phải ngắn hơn thời hạn giải quyết ({cell(r, i_res)}).")
                check_roles(f"Mức {name} - người chịu trách nhiệm", cell(r, i_own))
                levels.append((int(m.group(1)), name, fr, res))
            nums = [lv[0] for lv in levels]
            if len(levels) < 3:
                errors.append("Cần ít nhất 3 mức độ (ví dụ P1-P4).")
            if nums != sorted(nums) or len(set(nums)) != len(nums) or (nums and nums[0] != 1):
                errors.append(f"Các mức phải liên tục, không trùng, bắt đầu từ P1: {nums}")
            for a, b in zip(levels, levels[1:]):
                for k, label in ((2, "phản hồi đầu"), (3, "thời hạn giải quyết")):
                    if a[k] is not None and b[k] is not None:
                        if b[k] < a[k]:
                            errors.append(f"SLA {label} của {b[1]} ngắn hơn {a[1]} - mức thấp hơn phải có thời gian bằng hoặc dài hơn.")
                        elif b[k] == a[k]:
                            warnings.append(f"SLA {label} của {a[1]} và {b[1]} bằng nhau - xem lại có cần phân biệt không.")

    # 5. Các bước
    t = tables(heading_section(text, "Các bước xử lý"))
    if not t:
        errors.append("Mục Các bước xử lý không có bảng.")
    else:
        header, rows = t[0]
        i_step, i_job = col(header, "bước"), col(header, "việc")
        i_who, i_time, i_out = col(header, "người làm"), col(header, "thời gian"), col(header, "kết quả", "đầu ra")
        if None in (i_who, i_time, i_out):
            errors.append("Bảng các bước thiếu cột Người làm / Thời gian tối đa / Kết quả đầu ra.")
        else:
            if len(rows) < 4:
                warnings.append(f"Chỉ có {len(rows)} bước - quy trình khiếu nại thường có 6-10 bước (tiếp nhận tới đóng ticket).")
            for r in rows:
                name = f"Bước {cell(r, i_step)} ({cell(r, i_job)[:40]})"
                for label, i in (("người làm", i_who), ("thời gian tối đa", i_time), ("kết quả đầu ra", i_out)):
                    if is_empty(cell(r, i)):
                        errors.append(f"{name}: chưa có {label}.")
                check_roles(f"{name} - người làm", cell(r, i_who))

    # 7. Ma trận leo thang
    sec = heading_section(text, "Ma trận leo thang")
    t = tables(sec)
    if not t:
        errors.append("Mục Ma trận leo thang không có bảng.")
    else:
        header, rows = t[0]
        i_cond, i_to = col(header, "điều kiện"), col(header, "chuyển lên", "người nhận")
        i_type, i_from = col(header, "loại"), col(header, "chuyển từ")
        if i_cond is None or i_to is None:
            errors.append("Ma trận leo thang thiếu cột Điều kiện kích hoạt hoặc Chuyển lên.")
        else:
            if not rows:
                errors.append("Ma trận leo thang chưa có dòng nào.")
            for n, r in enumerate(rows, 1):
                if is_empty(cell(r, i_cond)):
                    errors.append(f"Leo thang dòng {n}: chưa có điều kiện kích hoạt.")
                if is_empty(cell(r, i_to)):
                    errors.append(f"Leo thang dòng {n}: chưa có người nhận (chuyển lên ai).")
                check_roles(f"Leo thang dòng {n} - chuyển lên", cell(r, i_to))
                if i_from is not None:
                    check_roles(f"Leo thang dòng {n} - chuyển từ", cell(r, i_from))
            types = " ".join(cell(r, i_type) if i_type is not None else cell(r, i_cond) for r in rows).lower()
            for ty in ESC_TYPES:
                if ty not in types:
                    warnings.append(f"Ma trận leo thang chưa có loại kích hoạt '{ty}'.")

    # 8. Đền bù
    t = tables(heading_section(text, "Quyền hạn đền bù"))
    if not t:
        errors.append("Mục Quyền hạn đền bù không có bảng.")
    else:
        header, rows = t[0]
        i_amt, i_role = col(header, "hạn mức"), col(header, "vai trò")
        if i_amt is None:
            errors.append("Bảng đền bù thiếu cột Hạn mức.")
        else:
            prev = None
            for r in rows:
                v = to_vnd(cell(r, i_amt))
                who = cell(r, i_role) or cell(r, 0)
                if v is None:
                    errors.append(f"Đền bù '{who}': không đọc được hạn mức '{cell(r, i_amt)}' (ghi dạng '300.000 đ', '2 triệu đ', 'Trên 5.000.000 đ').")
                    continue
                if prev is not None and v <= prev:
                    errors.append(f"Đền bù '{who}': hạn mức phải lớn hơn cấp dưới.")
                prev = v
                if i_role is not None:
                    check_roles(f"Đền bù - vai trò", cell(r, i_role))
            if len(rows) < 2:
                warnings.append("Bảng đền bù chỉ có 1 cấp - nên phân ít nhất 2 cấp để nhân viên tuyến đầu tự xử lý việc nhỏ.")

    # 9. Sơ đồ + mẫu phản hồi
    if not re.search(r"```mermaid\s*\n\s*(flowchart|graph)\b", heading_section(text, "Sơ đồ"), re.I):
        errors.append("Mục Sơ đồ chưa có khối ```mermaid bắt đầu bằng flowchart/graph.")
    resp = heading_section(text, "Mẫu phản hồi", level_max=2)
    for st in RESPONSE_STAGES:
        body = heading_section(resp, st, level_max=4)
        if not re.search(rf"^#+[^\n]*{re.escape(st)}", resp, re.M | re.I):
            errors.append(f"Thiếu mẫu phản hồi giai đoạn: {st}")
        elif len(re.sub(r"\s+", " ", body).strip()) < 30:
            errors.append(f"Mẫu phản hồi '{st}' quá ngắn hoặc trống.")

    # 10. KPI
    t = tables(heading_section(text, "KPI"))
    if not t:
        errors.append("Mục KPI không có bảng.")
    else:
        header, rows = t[0]
        i_target = col(header, "chỉ tiêu", "mục tiêu")
        if i_target is None:
            errors.append("Bảng KPI thiếu cột Chỉ tiêu.")
        else:
            for r in rows:
                if not re.search(r"\d", cell(r, i_target)):
                    errors.append(f"KPI '{cell(r, 0)}': chỉ tiêu phải có con số đo được.")
            if len(rows) < 4:
                warnings.append("Nên theo dõi ít nhất 4 KPI (phản hồi đầu, đạt SLA, hài lòng, mở lại...).")

    # 11. Cần xác nhận
    confirm = heading_section(text, "Cần xác nhận").strip()
    body = text.replace(confirm, "") if confirm else text
    if any(u in body for u in UNCERTAIN) and (not confirm or confirm.lstrip("- ").lower().startswith("không có")):
        errors.append("Có 'Chưa rõ'/'Chưa xác định' nhưng mục Cần xác nhận đang trống.")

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
