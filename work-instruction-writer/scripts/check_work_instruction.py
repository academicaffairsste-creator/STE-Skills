#!/usr/bin/env python3
"""Kiểm tra hướng dẫn công việc 1 trang (markdown) theo mẫu assets/huong-dan-cong-viec-template.md.

Kiểm tra:
1. Đủ các mục bắt buộc; không còn chỗ trống {...} của mẫu.
2. Bảng thông tin đầu trang có mã tài liệu, phiên bản, ngày hiệu lực dd/mm/yyyy hợp lệ.
3. Tối đa 8 bước, đánh số liên tục; mỗi bước <= 15 chữ, mở đầu bằng động từ,
   có "Điểm chính:" và "Lý do:" (cùng dòng hoặc dòng riêng).
4. Cảnh báo chỉ dùng 4 cấp NGUY HIỂM / CẢNH BÁO / CHÚ Ý / LƯU Ý, đặt TRƯỚC bước liên quan,
   cấp không quá thấp so với hậu quả ghi trong câu.
5. Mục Đồ bảo hộ có nội dung; mục Khi có sự cố có hành động dừng và số liên lạc.
6. Mục Phê duyệt có người phê duyệt và ngày hiệu lực.
7. Bảng "Đối chiếu cảnh báo": mỗi dòng có vị trí hợp lệ; với --source hoặc --safety-list,
   MỌI câu an toàn của quy trình gốc (AT01, AT02...) đều phải có mặt.
8. Ước lượng độ dài phần in để vừa 1 trang.

Cách dùng:
    python check_work_instruction.py hdcv.md --source quy_trinh_goc.docx
    python check_work_instruction.py hdcv.md --safety-list ds_an_toan.json
    python check_work_instruction.py hdcv.md --source goc.md --print-md hdcv_in.md
        (--print-md: khi ĐẠT, ghi bản chỉ gồm phần in dán máy, bỏ bảng đối chiếu)
Thoát mã 0 nếu đạt, 1 nếu có lỗi.
"""
import argparse
import importlib.util
import json
import re
import sys
from datetime import datetime
from pathlib import Path

LEVELS = ["NGUY HIỂM", "CẢNH BÁO", "CHÚ Ý", "LƯU Ý"]  # cao -> thấp
REQUIRED = [
    ("Đồ bảo hộ", "Đồ bảo hộ bắt buộc"),
    ("Tuyệt đối không", "Tuyệt đối không làm"),
    ("Các bước", "Các bước thực hiện"),
    ("Khi có sự cố", "Khi có sự cố"),
    ("Phê duyệt", "Phê duyệt"),
    ("Đối chiếu cảnh báo", "Đối chiếu cảnh báo"),
]
MAX_STEPS, MAX_WORDS = 8, 15
EMPTY = {"", "-", "--", "...", "…", "?", "không có", "chưa có", "chưa rõ", "chưa xác định", "n/a"}

VERBS_2 = {
    "kiểm tra", "vệ sinh", "chuẩn bị", "bàn giao", "lau chùi", "quan sát", "đối chiếu", "so sánh",
    "phân loại", "sắp xếp", "điều chỉnh", "cài đặt", "khởi động", "ghi chép", "thông báo", "đóng gói",
    "dán nhãn", "bôi trơn", "châm dầu", "thay thế", "nhận ca", "giao ca", "xác nhận", "báo cáo",
    "bấm nút", "nhấn nút", "ấn nút", "đi giày", "đội mũ", "rửa tay", "cất giữ", "kiểm đếm", "chờ đợi",
    "lựa chọn", "di chuyển", "vận chuyển", "tháo lắp", "nạp liệu", "cấp liệu", "xả bỏ",
}
VERBS_1 = {
    "bật", "tắt", "nhấn", "ấn", "bấm", "giữ", "xoay", "vặn", "kéo", "đẩy", "mở", "đóng", "đặt", "lắp",
    "tháo", "gắn", "kẹp", "chờ", "đợi", "xem", "đo", "đếm", "soát", "so", "ghi", "báo", "cất", "xếp",
    "dán", "bỏ", "khoá", "khóa", "treo", "ngắt", "cắt", "dừng", "đưa", "cho", "rút", "nạp", "đổ", "thêm",
    "chọn", "chỉnh", "cài", "bôi", "tra", "thay", "gỡ", "nhặt", "chuyển", "gọi", "rửa", "dọn", "quét",
    "xả", "bơm", "đeo", "mặc", "lấy", "lau", "kiểm", "thử", "chạy", "nhận", "giao", "đọc", "nghe",
    "cầm", "nâng", "hạ", "lùi", "tiến", "quấn", "buộc", "cột", "gấp", "trộn", "khuấy", "cân", "đóng",
    "sấy", "hàn", "mài", "khoan", "vít", "siết", "nới", "căn", "chỉnh", "đánh", "dập", "in", "quét",
    "ký", "nộp", "để", "tách", "gom", "phun", "rót", "múc", "đậy", "che", "vào", "ra", "đứng", "ngồi",
}
NOT_VERB_START = {"sau", "khi", "nếu", "trước", "việc", "công", "người", "máy", "bước", "các", "những",
                  "lưu", "chú", "cần", "phải", "nên", "không", "đảm", "tiến", "thực"}
SEVERE = re.compile(r"tử vong|chết|cụt|dập nát|điện giật|mất mạng|thương tật|mù|nổ|nghiền", re.I)
INJURY = re.compile(r"bỏng|đứt|kẹp|giật|thương|ngã|trượt|gãy tay|cụt|tử vong|chấn thương|bắn vào|mắt|chảy máu", re.I)
DATE_RE = re.compile(r"\b(\d{2}/\d{2}/\d{4})\b")
STEP_RE = re.compile(r"^\*\*Bước\s+(\d+)\s*[.:]\s*(.+?)\*\*\s*$")
WARN_RE = re.compile(r"^>\s*\*\*\s*([^*:]+?)\s*:?\s*\*\*\s*:?\s*(.*)$")
ID_RE = re.compile(r"\bAT\d{2,}\b")


def load_extractor():
    path = Path(__file__).resolve().parent / "extract_safety.py"
    spec = importlib.util.spec_from_file_location("extract_safety", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sections(text):
    """Trả về dict tiêu đề ## -> nội dung."""
    out, cur, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^##\s+(.*)$", line)
        if m:
            if cur is not None:
                out[cur] = "\n".join(buf)
            cur, buf = m.group(1).strip(), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf)
    return out


def find_section(secs, key):
    for title, body in secs.items():
        if key.lower() in title.lower():
            return title, body
    return None, None


def tables(block):
    """Danh sách bảng; mỗi bảng = (header, rows)."""
    res, cur = [], []
    for line in block.splitlines() + [""]:
        if line.strip().startswith("|"):
            cur.append(line.strip())
        elif cur:
            if len(cur) >= 2:
                split = lambda r: [c.strip() for c in r.strip("|").split("|")]
                res.append((split(cur[0]), [split(r) for r in cur[2:]]))
            cur = []
    return res


def col(header, name):
    for i, h in enumerate(header):
        if name.lower() in h.lower():
            return i
    return None


def words(s):
    return [w for w in re.split(r"\s+", s.strip()) if re.search(r"\w", w)]


def bare(s):
    return re.sub(r"[*_`]", "", s).strip()


def valid_date(s):
    m = DATE_RE.search(s or "")
    if not m:
        return None
    try:
        datetime.strptime(m.group(1), "%d/%m/%Y")
        return m.group(1)
    except ValueError:
        return None


def check_verb(title):
    ws = [w.strip(".,:;").lower() for w in words(bare(title))]
    if not ws:
        return "empty"
    if ws[0] in NOT_VERB_START:
        return "bad"
    if len(ws) > 1 and f"{ws[0]} {ws[1]}" in VERBS_2:
        return "ok"
    return "ok" if ws[0] in VERBS_1 else "unknown"


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="Hướng dẫn công việc dạng markdown")
    ap.add_argument("--source", help="Quy trình gốc (.txt/.md/.docx) để đối chiếu cảnh báo")
    ap.add_argument("--safety-list", help="File JSON do extract_safety.py --json tạo ra")
    ap.add_argument("--them-tu", default="", help="Từ khoá bổ sung (phải giống lúc chạy extract_safety.py)")
    ap.add_argument("--print-md", help="Khi đạt: ghi bản chỉ gồm phần in dán máy")
    args = ap.parse_args()

    text = Path(args.file).read_text(encoding="utf-8-sig")
    errors, warnings = [], []
    secs = sections(text)

    # 1. Mục bắt buộc, chỗ trống
    for key, label in REQUIRED:
        if find_section(secs, key)[0] is None:
            errors.append(f"Thiếu mục bắt buộc: {label}")
    leftovers = re.findall(r"\{[^{}\n]{1,80}\}", text)
    if leftovers:
        errors.append(f"Còn {len(leftovers)} chỗ trống của mẫu chưa điền, ví dụ: {leftovers[0]}")
    if not re.search(r"^#\s+\S", text, re.M):
        errors.append("Thiếu tiêu đề '# HƯỚNG DẪN CÔNG VIỆC: ...'")

    # 2. Bảng thông tin đầu trang
    head_block = text.split("\n## ", 1)[0]
    head_tables = tables(head_block)
    eff_date = None
    if not head_tables:
        errors.append("Thiếu bảng thông tin đầu trang (Mã tài liệu, Phiên bản, Ngày hiệu lực).")
    else:
        h, rows = head_tables[0]
        row = rows[0] if rows else []
        for name in ("Mã", "Phiên bản", "Ngày hiệu lực"):
            i = col(h, name)
            val = row[i] if i is not None and i < len(row) else ""
            if i is None or bare(val).lower() in EMPTY:
                errors.append(f"Bảng đầu trang thiếu '{name}'.")
            elif name == "Ngày hiệu lực":
                eff_date = valid_date(val)
                if not eff_date:
                    errors.append(f"Ngày hiệu lực '{val}' không đúng dạng dd/mm/yyyy hoặc không tồn tại.")

    # 3-4. Các bước và cảnh báo
    _, steps_body = find_section(secs, "Các bước")
    steps, warn_before = [], {}  # warn_before[n] = list cấp
    if steps_body is not None:
        pending, cur = [], None
        for raw in steps_body.splitlines():
            line = raw.strip()
            if not line:
                continue
            sm, wm = STEP_RE.match(line), WARN_RE.match(line)
            if wm:
                level = bare(wm.group(1)).strip()
                msg = wm.group(2).strip()
                if level not in LEVELS:
                    errors.append(f"Cấp cảnh báo '{level}' không hợp lệ (chỉ dùng: {', '.join(LEVELS)}, viết hoa).")
                else:
                    if level in ("CHÚ Ý", "LƯU Ý") and SEVERE.search(msg):
                        errors.append(f"Cảnh báo '{msg[:50]}' nói tới hậu quả nặng nhưng chỉ ghi {level} - nâng lên CẢNH BÁO hoặc NGUY HIỂM.")
                    elif level == "LƯU Ý" and INJURY.search(msg):
                        errors.append(f"Cảnh báo '{msg[:50]}' có nguy cơ gây thương tích nhưng ghi LƯU Ý (LƯU Ý chỉ dùng cho hỏng máy/hàng) - dùng CHÚ Ý trở lên.")
                    elif level == "NGUY HIỂM" and not SEVERE.search(msg):
                        warnings.append(f"NGUY HIỂM '{msg[:50]}' không nêu hậu quả nặng (tử vong, cụt, dập nát...). Kiểm tra lại có dùng NGUY HIỂM quá tay không.")
                    if pending and LEVELS.index(level) < LEVELS.index(pending[-1]):
                        warnings.append(f"Cảnh báo cấp {level} nên đặt trước cảnh báo cấp {pending[-1]} (xếp từ cao xuống thấp).")
                    if len(words(msg)) > 25:
                        warnings.append(f"Cảnh báo '{msg[:40]}...' dài {len(words(msg))} chữ - nên dưới 25 chữ.")
                    if not msg:
                        errors.append(f"Cảnh báo {level} không có nội dung.")
                pending.append(level if level in LEVELS else "LƯU Ý")
                continue
            if sm:
                n, title = int(sm.group(1)), sm.group(2).strip()
                cur = {"n": n, "title": title, "key": False, "why": False}
                steps.append(cur)
                warn_before[n] = pending
                pending = []
                continue
            if re.match(r"^>", line):
                warnings.append(f"Dòng trích dẫn không đúng dạng cảnh báo: '{line[:50]}' (dạng đúng: > **CẢNH BÁO:** nội dung).")
                continue
            if pending:
                errors.append(f"Cảnh báo {pending[-1]} không đứng ngay TRƯỚC một bước (dòng sau nó: '{line[:40]}'). Cảnh báo phải đặt trước bước liên quan.")
                pending = []
            if cur is None:
                continue
            content = bare(line.lstrip("-*+ "))
            if re.search(r"Điểm chính\s*:\s*\S", content):
                cur["key"] = True
            if re.search(r"Lý do\s*:\s*\S", content):
                cur["why"] = True
            for lv in LEVELS:
                if re.search(rf"\b{lv}\b", line) and not line.startswith(">"):
                    warnings.append(f"Bước {cur['n']}: có chữ '{lv}' trong thân bước - tách thành dòng cảnh báo đặt trước bước.")
        if pending:
            errors.append(f"Cảnh báo {pending[-1]} nằm cuối mục, sau bước cuối cùng - cảnh báo phải đặt TRƯỚC bước liên quan.")

        if not steps:
            errors.append("Mục Các bước thực hiện không có bước nào (dạng đúng: **Bước 1. Động từ ...**).")
        if len(steps) > MAX_STEPS:
            errors.append(f"Có {len(steps)} bước, vượt tối đa {MAX_STEPS}. Gộp bước hoặc tách thành 2 tờ hướng dẫn.")
        if steps and len(steps) < 3:
            warnings.append(f"Chỉ có {len(steps)} bước - kiểm tra có gộp quá nhiều không.")
        for k, st in enumerate(steps, 1):
            if st["n"] != k:
                errors.append(f"Số bước không liên tục: gặp Bước {st['n']} ở vị trí {k}.")
            nw = len(words(bare(st["title"])))
            if nw > MAX_WORDS:
                errors.append(f"Bước {st['n']} dài {nw} chữ (tối đa {MAX_WORDS}): '{st['title']}'")
            v = check_verb(st["title"])
            if v == "bad":
                errors.append(f"Bước {st['n']} không mở đầu bằng động từ: '{st['title']}' (ví dụ: Bật, Kiểm tra, Đặt...).")
            elif v == "unknown":
                warnings.append(f"Bước {st['n']}: chưa chắc '{words(st['title'])[0]}' là động từ - kiểm tra lại.")
            if not st["key"]:
                errors.append(f"Bước {st['n']} thiếu dòng 'Điểm chính:'.")
            if not st["why"]:
                errors.append(f"Bước {st['n']} thiếu dòng 'Lý do:'.")
        if not re.search(r"\[ẢNH\s*\d+\s*:", text):
            warnings.append("Chưa có chỗ để ảnh minh hoạ [ẢNH n: ...] - công nhân mới hiểu nhanh hơn khi có ảnh.")

    # 5. Đồ bảo hộ, cấm, sự cố
    _, ppe = find_section(secs, "Đồ bảo hộ")
    if ppe is not None:
        items = [bare(l.strip().lstrip("-*+ ")) for l in ppe.splitlines() if re.match(r"^\s*([-*+]|\d+[.)])\s+", l)]
        if not items or all(i.lower() in EMPTY for i in items):
            errors.append("Mục Đồ bảo hộ bắt buộc trống hoặc ghi 'Không có' - phải ghi rõ ít nhất trang phục, giày làm việc.")
    _, ban = find_section(secs, "Tuyệt đối không")
    if ban is not None and not re.search(r"^\s*([-*+]|\d+[.)])\s+\S", ban, re.M):
        warnings.append("Mục Tuyệt đối không làm chưa có gạch đầu dòng nào.")
    _, inc = find_section(secs, "Khi có sự cố")
    if inc is not None:
        if not inc.strip() or bare(inc).strip().lower() in EMPTY:
            errors.append("Mục Khi có sự cố trống.")
        else:
            if not re.search(r"dừng", inc, re.I):
                warnings.append("Mục Khi có sự cố chưa nói cách DỪNG máy (nút dừng khẩn, cầu dao).")
            if not re.search(r"\d", inc):
                warnings.append("Mục Khi có sự cố chưa có số điện thoại / số nội bộ để gọi.")

    # 6. Phê duyệt
    _, appr = find_section(secs, "Phê duyệt")
    if appr is not None:
        t = tables(appr)
        if not t:
            errors.append("Mục Phê duyệt cần bảng có cột Người phê duyệt và Ngày hiệu lực.")
        else:
            h, rows = t[0]
            row = rows[0] if rows else []
            i = col(h, "phê duyệt")
            if i is None or i >= len(row) or bare(row[i]).lower() in EMPTY:
                errors.append("Chưa có Người phê duyệt.")
            j = col(h, "ngày")
            d = valid_date(row[j]) if j is not None and j < len(row) else None
            if not d:
                errors.append("Mục Phê duyệt thiếu ngày hiệu lực hợp lệ (dd/mm/yyyy).")
            elif eff_date and d != eff_date:
                warnings.append(f"Ngày ở mục Phê duyệt ({d}) khác ngày hiệu lực đầu trang ({eff_date}).")

    # 7. Đối chiếu cảnh báo
    _, mapping = find_section(secs, "Đối chiếu cảnh báo")
    covered = set()
    if mapping is not None:
        t = tables(mapping)
        if not t:
            errors.append("Mục Đối chiếu cảnh báo cần bảng: Mã | Nội dung gốc | Vị trí trong bản 1 trang.")
        else:
            h, rows = t[0]
            i_id, i_pos = col(h, "mã"), col(h, "vị trí")
            if i_id is None or i_pos is None:
                errors.append("Bảng Đối chiếu cảnh báo thiếu cột 'Mã' hoặc 'Vị trí'.")
            else:
                step_nums = {s["n"] for s in steps}
                for r in rows:
                    ids = ID_RE.findall(r[i_id]) if i_id < len(r) else []
                    pos = bare(r[i_pos]) if i_pos < len(r) else ""
                    label = ", ".join(ids) or (r[i_id] if i_id < len(r) else "?")
                    if not ids:
                        if bare(r[i_id] if i_id < len(r) else "").lower() not in EMPTY:
                            warnings.append(f"Dòng đối chiếu '{label}' không có mã dạng ATnn.")
                        continue
                    covered.update(ids)
                    if not pos or pos.lower() in EMPTY:
                        errors.append(f"{label}: chưa ghi vị trí trong bản 1 trang.")
                        continue
                    if re.search(r"không áp dụng", pos, re.I):
                        reason = re.split(r"không áp dụng", pos, flags=re.I)[1]
                        if len(words(reason)) < 3:
                            errors.append(f"{label}: ghi 'Không áp dụng' nhưng thiếu lý do cụ thể.")
                        continue
                    ok_place = re.search(r"Bước\s*\d|Đồ bảo hộ|Tuyệt đối không|Khi có sự cố", pos, re.I)
                    if not ok_place:
                        errors.append(f"{label}: vị trí '{pos}' không trỏ tới mục nào (Trước Bước n / Bước n / Đồ bảo hộ / Tuyệt đối không làm / Khi có sự cố / Không áp dụng - lý do).")
                    for m in re.finditer(r"(Trước\s+)?Bước\s*(\d+)", pos, re.I):
                        n = int(m.group(2))
                        if n not in step_nums:
                            errors.append(f"{label}: trỏ tới Bước {n} nhưng không có bước này.")
                        elif m.group(1) and not warn_before.get(n):
                            errors.append(f"{label}: ghi 'Trước Bước {n}' nhưng không có cảnh báo nào đặt trước Bước {n}.")

    source_ids = None
    if args.safety_list:
        data = json.loads(Path(args.safety_list).read_text(encoding="utf-8"))
        source_ids = [it["id"] for it in data.get("items", [])]
        source_items = {it["id"]: it["text"] for it in data.get("items", [])}
    elif args.source:
        ex = load_extractor()
        extra = [w.strip() for w in args.them_tu.split(",") if w.strip()]
        items = ex.extract(ex.read_text(Path(args.source)), extra)
        source_ids = [it["id"] for it in items]
        source_items = {it["id"]: it["text"] for it in items}
    if source_ids is None:
        warnings.append("Chưa đối chiếu với quy trình gốc - chạy lại với --source hoặc --safety-list.")
    else:
        missing = [i for i in source_ids if i not in covered]
        for i in missing:
            errors.append(f"BỎ SÓT câu an toàn {i} của quy trình gốc: \"{source_items[i][:90]}\"")
        extra_ids = sorted(covered - set(source_ids))
        if extra_ids:
            warnings.append(f"Bảng đối chiếu có mã không có trong danh sách gốc: {', '.join(extra_ids)} (file gốc đã đổi?).")

    # 8. Độ dài phần in
    print_part = re.split(r"^##\s+[^\n]*Đối chiếu cảnh báo", text, flags=re.M)[0].rstrip() + "\n"
    n_words = len(words(re.sub(r"[|#>*\-]", " ", print_part)))
    n_lines = len([l for l in print_part.splitlines() if l.strip() and not re.match(r"^\|[-\s|:]+\|$", l.strip())])
    if n_words > 820 or n_lines > 65:
        warnings.append(f"Phần in khá dài ({n_words} chữ, {n_lines} dòng) - có thể không vừa 1 trang "
                        "(A3 cỡ chữ 16 hoặc A4 cỡ 10,5 với --compact). Rút gọn điểm chính, gộp dòng sự cố.")

    for w in warnings:
        print("CẢNH BÁO:", w)
    print(f"Thống kê: {len(steps)} bước, {sum(len(v) for v in warn_before.values())} cảnh báo trong các bước, "
          f"{len(covered)} mã an toàn đã đối chiếu" + (f"/{len(source_ids)} mã gốc" if source_ids is not None else "")
          + f", phần in {n_words} chữ.")
    if errors:
        for e in errors:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi)")
        sys.exit(1)
    if args.print_md:
        Path(args.print_md).write_text(print_part, encoding="utf-8")
        print(f"Đã ghi bản in: {args.print_md}")
    print("Kết quả: ĐẠT")


if __name__ == "__main__":
    main()
