#!/usr/bin/env python3
"""Kiểm tra ghi chú cuộc gọi (markdown) theo mẫu assets/mau-ghi-chu-cuoc-goi.md.

Mỗi cuộc gọi là một mục "## Cuộc gọi N: Tên khách", gồm các dòng "- **Trường:** giá trị".
Trường "Bước tiếp theo" có các dòng con: "  - Việc | Hạn: dd/mm/yyyy | Người làm: Họ tên".

Kiểm tra từng cuộc gọi:
 1. Đủ 19 trường, không trường nào trống; không còn chỗ trống {...} của mẫu.
 2. Thời gian gọi dạng "dd/mm/yyyy hh:mm", ngày có thật.
 3. Mức độ tiềm năng bắt đầu bằng Nóng / Ấm / Lạnh và có lý do sau dấu "-".
 4. Có ít nhất 1 bước tiếp theo; mỗi bước có việc, hạn dd/mm/yyyy hợp lệ (không trước ngày gọi),
    người làm. Người làm "Chưa rõ" thì mục Cần xác nhận phải nhắc tới.
 5. Không còn ngày tương đối chưa quy đổi (mai, tuần sau, thứ Sáu, sau Tết...) ở Hạn và Thời điểm
    dự kiến mua - được phép nếu đi kèm ngày/tháng cụ thể.
 6. Trường khai thác (nhu cầu, ngân sách, người quyết định, thời điểm, đối thủ) ghi "Chưa hỏi"
    thì "Câu hỏi lần sau" không được là "Không có".
 7. Tóm tắt đúng 1 câu, tối đa 45 tiếng.
 8. Số điện thoại (nếu có) đúng dạng Việt Nam 10 số bắt đầu bằng 0 hoặc +84; email đúng dạng.
 9. CẢNH BÁO: xếp Nóng nhưng chưa biết ngân sách / người quyết định / thời điểm; khách Nóng/Ấm
    không có việc nào trong 7 ngày; 2 cuộc gọi trùng công ty.

Cách dùng:
    python check_call_notes.py ghi_chu.md [ghi_chu_2.md ...]
Mã thoát: 0 = ĐẠT, 1 = có LỖI.
"""
import argparse
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

FIELDS = ["Thời gian gọi", "Sales phụ trách", "Người liên hệ", "Công ty", "Điện thoại / Email",
          "Ngành / Quy mô", "Nguồn khách", "Sản phẩm quan tâm", "Nhu cầu / Vấn đề", "Ngân sách",
          "Người quyết định & quy trình", "Thời điểm dự kiến mua", "Đối thủ đang cân nhắc",
          "Phản đối / Lo ngại", "Mức độ tiềm năng", "Bước tiếp theo", "Câu hỏi lần sau",
          "Tóm tắt 1 câu", "Cần xác nhận"]
DISCOVERY = ["Nhu cầu / Vấn đề", "Ngân sách", "Người quyết định & quy trình", "Thời điểm dự kiến mua",
             "Đối thủ đang cân nhắc"]
LEVELS = ["Nóng", "Ấm", "Lạnh"]
RELATIVE = re.compile(r"(?<!\w)(hôm nay|ngày mai|mai|ngày kia|mốt|tuần (này|sau|tới)|tháng (này|sau|tới)|"
                      r"năm (sau|tới)|quý (sau|tới)|thứ (hai|ba|tư|năm|sáu|bảy)|chủ nhật|cuối tuần|đầu tuần|"
                      r"giữa tháng|cuối tháng|đầu tháng|sau tết|trước tết|ra tết|cuối năm|đầu năm)(?!\w)", re.I)
DATE_RE = re.compile(r"\b(\d{2})/(\d{2})/(\d{4})\b")
MONTH_RE = re.compile(r"\b(\d{2}/\d{4}|[Qq]uý\s*[1-4]/\d{4})\b")


def parse_notes(text):
    """Trả về danh sách cuộc gọi: dict gồm 'title', 'fields' (tên -> chuỗi), 'steps' (list dict)."""
    calls = []
    parts = re.split(r"(?m)^(?=##\s+Cuộc gọi)", text)
    for p in parts:
        m = re.match(r"##\s+Cuộc gọi\s*([^:\n]*):?\s*(.*)", p)
        if not m:
            continue
        call = {"no": m.group(1).strip(), "title": m.group(2).strip(), "fields": {}, "steps": [], "raw": p}
        current = None
        for line in p.splitlines()[1:]:
            fm = re.match(r"^\s*[-*]\s+\*\*([^*]+?):\*\*\s*(.*)$", line)
            if fm and not line.startswith(("  ", "\t")):
                current = fm.group(1).strip()
                call["fields"][current] = fm.group(2).strip()
                continue
            sm = re.match(r"^\s{2,}[-*]\s+(.*)$", line) or re.match(r"^\t[-*]\s+(.*)$", line)
            if sm and current == "Bước tiếp theo":
                cells = [c.strip() for c in sm.group(1).split("|")]
                step = {"viec": cells[0], "han": "", "nguoi": "", "raw": sm.group(1)}
                for c in cells[1:]:
                    if c.lower().startswith("hạn"):
                        step["han"] = c.split(":", 1)[-1].strip()
                    elif c.lower().startswith("người làm"):
                        step["nguoi"] = c.split(":", 1)[-1].strip()
                call["steps"].append(step)
        calls.append(call)
    return calls


def parse_date(s):
    m = DATE_RE.search(s or "")
    if not m:
        return None
    try:
        return datetime.strptime(m.group(0), "%d/%m/%Y")
    except ValueError:
        return None


def call_datetime(call):
    try:
        return datetime.strptime(call["fields"].get("Thời gian gọi", "").strip()[:16], "%d/%m/%Y %H:%M")
    except ValueError:
        return None


def is_missing(v):
    return (v or "").strip().lower().startswith("chưa hỏi")


def norm_company(s):
    s = re.sub(r"\s+-\s+.*$", "", (s or "").lower())
    s = re.sub(r"\b(công ty|cty|tnhh|cổ phần|cp|chuỗi|trường|nhà hàng)\b", "", s)
    return re.sub(r"\W+", "", s)


def check_call(call):
    errors, warnings = [], []
    f = call["fields"]
    for name in FIELDS:
        if name not in f:
            errors.append(f"Thiếu trường '{name}'.")
        elif name != "Bước tiếp theo" and not f[name]:
            errors.append(f"Trường '{name}' để trống (ghi 'Chưa hỏi' hoặc 'Không có').")
    left = re.findall(r"\{[^{}\n]{1,80}\}", call["raw"])
    if left:
        errors.append(f"Còn chỗ trống của mẫu: {left[0]}")

    cdt = call_datetime(call)
    if "Thời gian gọi" in f and not cdt:
        errors.append(f"Thời gian gọi '{f['Thời gian gọi']}' không đúng dạng dd/mm/yyyy hh:mm.")

    lvl = f.get("Mức độ tiềm năng", "")
    lv = next((x for x in LEVELS if lvl.startswith(x)), None)
    if "Mức độ tiềm năng" in f:
        if not lv:
            errors.append(f"Mức độ tiềm năng phải bắt đầu bằng Nóng / Ấm / Lạnh, đang là '{lvl[:30]}'.")
        elif not re.match(rf"^{lv}\s*[-–:]\s*\S", lvl):
            errors.append("Mức độ tiềm năng thiếu lý do (dạng 'Ấm - lý do theo tiêu chí').")
    call["level"] = lv

    confirm = f.get("Cần xác nhận", "")
    if "Bước tiếp theo" in f and not call["steps"]:
        errors.append("Chưa có bước tiếp theo (dòng con '  - Việc | Hạn: dd/mm/yyyy | Người làm: ...').")
    for i, s in enumerate(call["steps"], 1):
        label = s["viec"][:40] or f"bước {i}"
        if not s["viec"]:
            errors.append(f"Bước {i}: thiếu nội dung việc.")
        d = parse_date(s["han"])
        if not s["han"]:
            errors.append(f"'{label}': thiếu hạn.")
        elif not d:
            errors.append(f"'{label}': hạn '{s['han']}' không phải ngày dd/mm/yyyy hợp lệ.")
        elif cdt and d.date() < cdt.date():
            errors.append(f"'{label}': hạn {s['han']} trước ngày gọi.")
        if s["han"] and RELATIVE.search(s["han"]) and not d:
            errors.append(f"'{label}': hạn '{s['han']}' còn là ngày tương đối, cần quy đổi.")
        if not s["nguoi"]:
            errors.append(f"'{label}': thiếu người làm (ghi 'Chưa rõ' nếu chưa giao).")
        elif s["nguoi"].lower().startswith("chưa rõ") and confirm.lower().startswith("không có"):
            errors.append(f"'{label}': người làm 'Chưa rõ' nhưng mục Cần xác nhận đang 'Không có'.")
        s["date"] = d

    tg = f.get("Thời điểm dự kiến mua", "")
    if tg and RELATIVE.search(tg) and not (DATE_RE.search(tg) or MONTH_RE.search(tg)):
        errors.append(f"Thời điểm dự kiến mua '{tg[:50]}' còn là mốc tương đối, cần quy đổi sang ngày/tháng cụ thể.")

    missing = [x for x in DISCOVERY if is_missing(f.get(x))]
    q = f.get("Câu hỏi lần sau", "")
    if missing and (not q or q.lower().startswith("không có")):
        errors.append(f"Các trường {', '.join(missing)} ghi 'Chưa hỏi' nhưng chưa có câu hỏi lần sau.")

    tt = f.get("Tóm tắt 1 câu", "")
    if tt:
        body = tt.rstrip(" .!?")
        if re.search(r"[.!?]\s+\S", body):
            errors.append("Tóm tắt phải đúng 1 câu.")
        n = len(re.findall(r"\w+", tt))
        if n > 45:
            errors.append(f"Tóm tắt dài {n} tiếng (tối đa 45).")

    contact = f.get("Điện thoại / Email", "")
    for ph in re.findall(r"(?:\+84|0)[\d .]{8,14}\d", contact):
        digits = re.sub(r"\D", "", ph)
        if digits.startswith("84"):
            digits = "0" + digits[2:]
        if not re.fullmatch(r"0\d{9}", digits):
            errors.append(f"Số điện thoại '{ph.strip()}' không đúng dạng 10 số - kiểm tra nhận dạng giọng nói.")
    for em in re.findall(r"\S+@\S+", contact):
        if not re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", em.strip(".,;")):
            errors.append(f"Email '{em}' không đúng dạng.")

    if lv == "Nóng":
        weak = [x for x in ("Ngân sách", "Người quyết định & quy trình", "Thời điểm dự kiến mua") if is_missing(f.get(x))]
        if weak:
            warnings.append(f"Xếp Nóng nhưng chưa biết: {', '.join(weak)} - xem lại tiêu chí.")
    if lv in ("Nóng", "Ấm") and cdt and call["steps"]:
        dates = [s["date"] for s in call["steps"] if s.get("date")]
        if dates and min(dates) > cdt + timedelta(days=7):
            warnings.append(f"Khách {lv} nhưng việc gần nhất sau hơn 7 ngày - cân nhắc chạm lại sớm hơn.")
    return errors, warnings


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", help="File ghi chú .md")
    args = ap.parse_args()
    calls = []
    for fp in args.files:
        found = parse_notes(Path(fp).read_text(encoding="utf-8-sig"))
        if not found:
            print(f"LỖI [{fp}]: không thấy mục '## Cuộc gọi N: ...'.")
            sys.exit(1)
        calls += found
    total, seen = 0, {}
    counts = {x: 0 for x in LEVELS}
    for c in calls:
        errors, warnings = check_call(c)
        key = norm_company(c["fields"].get("Công ty", c["title"]))
        if key and key in seen:
            warnings.append(f"Trùng công ty với cuộc gọi {seen[key]} - gộp hoặc ghi rõ là cuộc gọi khác.")
        seen.setdefault(key, c["no"])
        if c.get("level"):
            counts[c["level"]] += 1
        print(f"== Cuộc gọi {c['no']}: {c['title']} - {'ĐẠT' if not errors else 'CHƯA ĐẠT'} "
              f"({len(errors)} lỗi, {len(warnings)} cảnh báo)")
        for e in errors:
            print("   LỖI:", e)
        for w in warnings:
            print("   CẢNH BÁO:", w)
        total += len(errors)
    print(f"\nTổng: {len(calls)} cuộc gọi | Nóng {counts['Nóng']} - Ấm {counts['Ấm']} - Lạnh {counts['Lạnh']}")
    print(f"Kết quả: {'ĐẠT' if not total else f'CHƯA ĐẠT ({total} lỗi)'}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
