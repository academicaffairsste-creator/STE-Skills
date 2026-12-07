#!/usr/bin/env python3
"""Kiểm tra bản tóm tắt 1 trang gộp từ nhiều báo cáo tuần (mẫu assets/tom-tat-1-trang-template.md).

Kiểm tra:
1. Độ dài: không quá --toi-da-tu từ (mặc định 600 - vừa 1 trang A4 khi xuất Word với --compact --size 10.5).
2. Có dòng "Điều cần biết ngay" và đủ 7 mục; không còn chỗ trống {…}.
3. Mỗi người/nhóm có một dòng ở mục 1, trạng thái Xanh/Vàng/Đỏ/Chưa nộp.
   Danh sách người lấy từ file gộp (--gop, kết quả collect_reports.py) và/hoặc --nguoi.
4. Mỗi dòng ở mục 1-4 có nguồn [Nhãn] và nhãn đó có thật.
5. Mục 3: mỗi việc có hạn (dd/mm/yyyy hoặc "Chưa rõ") và được xếp theo hạn tăng dần, "Chưa rõ" ở cuối.
6. Mục 4: cột Loại ghi "Sự thật" hoặc "Nhận định".
7. Không bỏ sót vướng mắc: người có tín hiệu vướng mắc trong file gộp phải xuất hiện ở mục 2.
   Báo cáo thiếu mục (theo file gộp) hoặc người chưa nộp phải được nhắc ở mục 6.
8. Cảnh báo từ ngữ làm mềm tin xấu ("hơi chậm", "cơ bản ổn"...).

Cách dùng:
    python check_digest.py tom_tat.md --gop gop.md
    python check_digest.py tom_tat.md --nguoi "Ngọc,Long,Tuấn,Hân,Hồng,Thắng" --toi-da-tu 700
Mã thoát: 0 = ĐẠT, 1 = CHƯA ĐẠT.
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

SECTIONS = [
    ("1", "Tiến độ chung"),
    ("2", "Ai đang gặp khó"),
    ("3", "cần anh/chị quyết định"),
    ("4", "Rủi ro lan sang nhóm khác"),
    ("5", "Điểm sáng"),
    ("6", "Mâu thuẫn và thông tin thiếu"),
    ("7", "Câu hỏi nên hỏi lại"),
]
STATUSES = {"xanh", "vàng", "đỏ", "chưa nộp"}
SOFTENERS = ["hơi chậm", "chậm một chút", "chậm chút", "cơ bản ổn", "cơ bản hoàn thành", "tương đối ổn",
             "không đáng kể", "khá ổn", "nhìn chung ổn", "vẫn ổn", "trục trặc nhỏ", "một vài khó khăn nhỏ"]
DATE_RE = re.compile(r"(\d{1,2})/(\d{1,2})/(\d{4})")


def section(text, key):
    m = re.search(rf"^##\s+[^\n]*{re.escape(key)}[^\n]*\n(.*?)(?=^##\s|\Z)", text, re.S | re.M | re.I)
    return m.group(1) if m else None


def table(block):
    rows = [l.strip() for l in (block or "").splitlines() if l.strip().startswith("|")]
    if len(rows) < 2:
        return None, []
    sp = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    return sp(rows[0]), [sp(r) for r in rows[2:]]


def col(h, *names):
    for i, x in enumerate(h or []):
        if any(n in x.lower() for n in names):
            return i
    return None


def cites(s):
    out = []
    for grp in re.findall(r"\[([^\[\]]+)\]", s or ""):
        out += [x.strip() for x in re.split(r"[,;]", grp) if x.strip()]
    return out


def read_gop(path):
    """Lấy nhãn, nhãn có tín hiệu vướng mắc, nhãn thiếu mục, người chưa nộp từ file gộp."""
    text = Path(path).read_text(encoding="utf-8")
    labels = re.findall(r"^===== NGUỒN \[(.+?)\]", text, re.M)
    blockers, incomplete = set(), set()
    for m in re.finditer(r"^\| \[(.+?)\] \|(.*)$", text, re.M):
        cells = [c.strip() for c in m.group(2).split("|")]
        if len(cells) >= 8:
            if cells[5] != "Không có":
                incomplete.add(m.group(1))
            if cells[6].isdigit() and int(cells[6]) > 0:
                blockers.add(m.group(1))
    m = re.search(r"Chưa thấy báo cáo của: ([^\n.]+)", text)
    missing = [x.strip() for x in m.group(1).split(",")] if m and "Không có" not in m.group(1) else []
    return labels, blockers, incomplete, missing


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Kiểm tra bản tóm tắt 1 trang của báo cáo tuần nhóm.")
    ap.add_argument("file", help="Bản tóm tắt .md")
    ap.add_argument("--gop", help="File gộp do collect_reports.py tạo (để đối chiếu người, vướng mắc, báo cáo thiếu)")
    ap.add_argument("--nguoi", default="", help='Danh sách nhãn/tên gọi phải có, cách nhau dấu phẩy')
    ap.add_argument("--toi-da-tu", type=int, default=600, help="Số từ tối đa (mặc định 600 ~ 1 trang A4 khi xuất --compact --size 10.5)")
    a = ap.parse_args()
    text = Path(a.file).read_text(encoding="utf-8")
    errors, warnings = [], []

    labels, blockers, incomplete, missing = ([], set(), set(), [])
    if a.gop:
        labels, blockers, incomplete, missing = read_gop(a.gop)
        if not labels:
            warnings.append("File gộp không có dòng '===== NGUỒN [...]' - không đối chiếu được người.")
    people = list(dict.fromkeys(labels + [x.strip() for x in a.nguoi.split(",") if x.strip()] + missing))
    known = set(people)

    # 1. độ dài
    body = "\n".join(l for l in text.splitlines() if not re.match(r"^\s*\|?\s*-{3}", l))
    words = len(re.findall(r"\w+", re.sub(r"[|#*>\[\]]", " ", body)))
    if words > a.toi_da_tu:
        errors.append(f"Dài {words} từ, vượt {a.toi_da_tu} từ (quá 1 trang). Rút gọn mục 1, 5, 7 trước; "
                      "không cắt vướng mắc và quyết định.")

    # 2. cấu trúc
    if not re.search(r"Điều cần biết ngay", text):
        errors.append("Thiếu dòng 'Điều cần biết ngay' ở đầu bản tóm tắt.")
    blocks = {}
    for num, key in SECTIONS:
        b = section(text, key)
        if b is None:
            errors.append(f"Thiếu mục {num} ({key}).")
        blocks[num] = b or ""
    left = re.findall(r"\{[^{}\n]{1,80}\}", text)
    if left:
        errors.append(f"Còn {len(left)} chỗ trống của mẫu, ví dụ: {left[0]}")

    def check_sources(num, rows, h, name_idx=0):
        i_src = col(h, "nguồn")
        if i_src is None:
            errors.append(f"Bảng mục {num} thiếu cột Nguồn.")
            return
        for r in rows:
            src = cites(r[i_src] if i_src < len(r) else "")
            who = r[name_idx] if r else "?"
            if not src:
                errors.append(f"Mục {num}, dòng '{who[:40]}': thiếu nguồn [Nhãn].")
            elif known:
                bad = [s for s in src if s not in known]
                if bad:
                    errors.append(f"Mục {num}, dòng '{who[:40]}': nguồn {bad} không khớp nhãn báo cáo nào "
                                  f"({', '.join(sorted(known))}).")

    # 3. mục 1
    h1, r1 = table(blocks["1"])
    if h1 is None:
        errors.append("Mục 1 phải là bảng: Người / nhóm | Trạng thái | Điểm chính | Nguồn.")
    else:
        i_st = col(h1, "trạng thái")
        for r in r1:
            st = (r[i_st] if i_st is not None and i_st < len(r) else "").strip().lower()
            if st not in STATUSES:
                errors.append(f"Mục 1, '{r[0]}': trạng thái '{st}' phải là Xanh/Vàng/Đỏ/Chưa nộp.")
        check_sources("1", r1, h1)
        names = " ".join(r[0] for r in r1)
        for p in people:
            if p not in names and not any(p in " ".join(r) for r in r1):
                errors.append(f"Mục 1 thiếu dòng cho [{p}].")
        for p in missing:
            row = next((r for r in r1 if p in r[0]), None)
            if row and "chưa nộp" not in " ".join(row).lower():
                errors.append(f"[{p}] chưa nộp báo cáo nhưng mục 1 không ghi 'Chưa nộp'.")

    # 4. mục 2 - không bỏ sót vướng mắc
    h2, r2 = table(blocks["2"])
    if h2 is not None:
        check_sources("2", r2, h2)
    sec2 = blocks["2"]
    for p in sorted(blockers):
        if p not in sec2:
            errors.append(f"Báo cáo [{p}] có tín hiệu vướng mắc nhưng mục 2 không nhắc tới - đọc lại, "
                          f"nếu thực sự không vướng thì thêm dòng '{p} | Không có vướng mắc (đã kiểm tra)'.")

    # 5. mục 3 - quyết định xếp theo hạn
    h3, r3 = table(blocks["3"])
    if h3 is None:
        if not blocks["3"].strip().lower().startswith("không có"):
            errors.append("Mục 3 phải là bảng (Hạn | Việc cần quyết định | Phương án | Nguồn) hoặc ghi 'Không có'.")
    else:
        check_sources("3", r3, h3, name_idx=1 if len(h3) > 1 else 0)
        i_due = col(h3, "hạn")
        prev, seen_unknown = None, False
        for r in r3:
            due = r[i_due] if i_due is not None and i_due < len(r) else ""
            m = DATE_RE.search(due)
            what = r[1][:40] if len(r) > 1 else "?"
            if not m:
                if "chưa rõ" in due.lower():
                    seen_unknown = True
                    continue
                errors.append(f"Mục 3, '{what}': hạn '{due}' phải là dd/mm/yyyy hoặc 'Chưa rõ'.")
                continue
            try:
                d = datetime(int(m.group(3)), int(m.group(2)), int(m.group(1)))
            except ValueError:
                errors.append(f"Mục 3, '{what}': ngày '{m.group(0)}' không tồn tại.")
                continue
            if seen_unknown:
                errors.append(f"Mục 3: việc có hạn '{m.group(0)}' đứng sau việc 'Chưa rõ' - đưa 'Chưa rõ' xuống cuối.")
            if prev and d < prev:
                errors.append(f"Mục 3 chưa xếp theo hạn: '{m.group(0)}' đứng sau {prev:%d/%m/%Y}.")
            prev = d

    # 6. mục 4 - sự thật / nhận định
    h4, r4 = table(blocks["4"])
    if h4 is not None:
        check_sources("4", r4, h4)
        i_type = col(h4, "loại")
        if i_type is None:
            errors.append("Bảng mục 4 thiếu cột Loại (Sự thật / Nhận định).")
        else:
            for r in r4:
                t = (r[i_type] if i_type < len(r) else "").lower()
                if not (t.startswith("sự thật") or t.startswith("nhận định")):
                    errors.append(f"Mục 4, '{r[0][:40]}': cột Loại phải bắt đầu bằng 'Sự thật' hoặc 'Nhận định'.")
    elif not blocks["4"].strip().lower().startswith("không có"):
        errors.append("Mục 4 phải là bảng hoặc ghi 'Không có'.")

    # 7. mục 6 - báo cáo thiếu / chưa nộp phải được nêu
    for p in sorted(incomplete) + missing:
        if p not in blocks["6"]:
            errors.append(f"Báo cáo [{p}] thiếu mục hoặc chưa nộp nhưng mục 6 không nêu.")

    for s in ("5", "6"):
        if not blocks[s].strip():
            errors.append(f"Mục {s} trống (ghi 'Không có' nếu không có nội dung).")
    h7, r7 = table(blocks["7"])
    if h7 is None and not blocks["7"].strip().lower().startswith("không có"):
        errors.append("Mục 7 phải là bảng Hỏi ai | Câu hỏi.")
    for r in r7:
        if len(r) < 2 or not r[0] or not r[1]:
            errors.append("Mục 7: mỗi dòng cần người được hỏi và câu hỏi.")

    low = text.lower()
    for w in SOFTENERS:
        if w in low:
            warnings.append(f"Có cụm làm mềm tin xấu '{w}' - thay bằng sự việc và con số.")

    for w in warnings:
        print("CẢNH BÁO:", w)
    if errors:
        for e in errors:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi, {words} từ)")
        sys.exit(1)
    print(f"Độ dài: {words}/{a.toi_da_tu} từ. Người có mặt: {len(people) or 'không đối chiếu'}.")
    print("Kết quả: ĐẠT")


if __name__ == "__main__":
    main()
