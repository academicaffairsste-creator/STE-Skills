#!/usr/bin/env python3
"""Sinh sơ đồ Mermaid dạng làn (swimlane) từ bảng các bước và bảng điểm quyết định của SOP.

Đọc file SOP Markdown (theo mẫu assets/sop-template.md):
- Bảng "Các bước thực hiện": cột Bước, Việc cần làm, Người làm, Tiếp theo.
- Bảng "Điểm quyết định": cột Mã, Tại bước, Câu hỏi, Nếu Có, Nếu Không.
Mỗi vai trò thành một làn (subgraph); nút quyết định nằm cùng làn với người làm của bước chứa nó.
Như vậy sơ đồ luôn khớp đúng bảng - sửa bảng rồi chạy lại, không vẽ tay.

Cách dùng:
    python steps_to_mermaid.py sop.md                 # in khối mermaid ra màn hình
    python steps_to_mermaid.py sop.md --write         # thay khối ```mermaid``` trong file
    python steps_to_mermaid.py sop.md --start "Khách yêu cầu đổi trả" --max-label 38
Mã thoát 0 = thành công, 1 = không đọc được bảng.
"""
import argparse
import re
import sys
from pathlib import Path


def section(text, title):
    m = re.search(rf"^#+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^#{{1,2}} |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def first_table(block):
    rows = [l.strip() for l in block.splitlines() if l.strip().startswith("|")]
    if len(rows) < 2:
        return None, []
    split = lambda r: [c.strip() for c in r.strip("|").split("|")]
    return split(rows[0]), [split(r) for r in rows[2:]]


def col(header, *names):
    for i, h in enumerate(header):
        if any(n in h.lower() for n in names):
            return i
    return None


def plain(s):
    return re.sub(r"[*_`]", "", s or "").strip()


def targets(value):
    v = plain(value)
    found = re.findall(r"\b([BD]\d+)\b", v)
    if "kết thúc" in v.lower():
        found.append("KT")
    return found


def label(text, n):
    t = plain(text).replace('"', "'")
    t = re.sub(r"<br\s*/?>", " ", t)
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def build(text, start_label, max_label):
    sh, srows = first_table(section(text, "Các bước thực hiện"))
    if sh is None:
        raise ValueError("Không tìm thấy bảng trong mục 'Các bước thực hiện'.")
    i_id, i_task, i_who, i_next = col(sh, "bước"), col(sh, "việc"), col(sh, "người làm", "người thực hiện"), col(sh, "tiếp theo")
    if None in (i_id, i_task, i_who, i_next):
        raise ValueError("Bảng các bước cần cột: Bước | Việc cần làm | Người làm | ... | Tiếp theo.")
    steps = []
    for r in srows:
        sid = plain(r[i_id]) if i_id < len(r) else ""
        if re.fullmatch(r"B\d+", sid):
            steps.append((sid, r[i_task], plain(r[i_who]), targets(r[i_next])))
    dh, drows = first_table(section(text, "Điểm quyết định"))
    decisions = []
    if dh is not None:
        i_d, i_at, i_q = col(dh, "mã"), col(dh, "tại bước"), col(dh, "câu hỏi")
        i_y, i_n = col(dh, "nếu có"), col(dh, "nếu không")
        i_by = col(dh, "người quyết định")
        if None not in (i_d, i_at, i_q, i_y, i_n):
            for r in drows:
                did = plain(r[i_d]) if i_d < len(r) else ""
                if re.fullmatch(r"D\d+", did):
                    by = plain(r[i_by]) if i_by is not None and i_by < len(r) else ""
                    decisions.append((did, plain(r[i_at]), r[i_q], targets(r[i_y]), targets(r[i_n]), by))

    who_of = {s[0]: s[2] for s in steps}
    lanes = []
    for s in steps:
        if s[2] not in lanes:
            lanes.append(s[2])
    lane_nodes = {l: [] for l in lanes}
    for sid, task, who, _ in steps:
        lane_nodes[who].append(f'{sid}["{sid}. {label(task, max_label)}"]')
    for did, at, q, _, _, by in decisions:
        # Nút quyết định nằm ở làn của người quyết định (nếu là vai trò có trong bảng bước),
        # nếu không thì ở làn của người làm bước chứa nó.
        lane = by if by in lane_nodes else who_of.get(at, lanes[0] if lanes else "Khác")
        lane_nodes.setdefault(lane, []).append(f'{did}{{"{did}. {label(q, max_label)}"}}')

    out = ["flowchart TB", f'    BD(["Bắt đầu: {label(start_label, max_label)}"])', '    KT(["Kết thúc"])']
    for k, lane in enumerate(lane_nodes, 1):
        out.append(f'    subgraph L{k}["{label(lane, 40)}"]')
        out.append("        direction TB")
        out += [f"        {n}" for n in lane_nodes[lane]]
        out.append("    end")
    if steps:
        out.append(f"    BD --> {steps[0][0]}")
    for sid, _, _, nxt in steps:
        for t in nxt:
            out.append(f"    {sid} --> {t}")
    for did, _, _, yes, no, _ in decisions:
        for t in yes:
            out.append(f"    {did} -->|Có| {t}")
        for t in no:
            out.append(f"    {did} -->|Không| {t}")
    out.append("    classDef qd fill:#FFF4CE,stroke:#B58900")
    if decisions:
        out.append("    class " + ",".join(d[0] for d in decisions) + " qd")
    return "```mermaid\n" + "\n".join(out) + "\n```"


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Sinh sơ đồ Mermaid swimlane từ bảng bước của SOP.")
    ap.add_argument("file", help="File SOP .md")
    ap.add_argument("--write", action="store_true", help="Ghi đè khối ```mermaid``` có sẵn trong file (hoặc chèn vào mục Sơ đồ quy trình)")
    ap.add_argument("--start", default="Có yêu cầu", help="Nhãn nút Bắt đầu (sự kiện kích hoạt quy trình)")
    ap.add_argument("--max-label", type=int, default=60, help="Số ký tự tối đa của nhãn nút")
    args = ap.parse_args()
    path = Path(args.file)
    text = path.read_text(encoding="utf-8")
    try:
        block = build(text, args.start, args.max_label)
    except ValueError as e:
        print("LỖI:", e)
        sys.exit(1)
    if not args.write:
        print(block)
        return
    if re.search(r"```mermaid.*?```", text, re.S):
        text = re.sub(r"```mermaid.*?```", lambda _: block, text, count=1, flags=re.S)
    else:
        m = re.search(r"^#+[^\n]*Sơ đồ quy trình[^\n]*\n", text, re.M)
        if not m:
            print("LỖI: không tìm thấy mục 'Sơ đồ quy trình' để chèn sơ đồ.")
            sys.exit(1)
        text = text[: m.end()] + "\n" + block + "\n" + text[m.end():]
    path.write_text(text, encoding="utf-8")
    print(f"Đã cập nhật sơ đồ trong {path}")


if __name__ == "__main__":
    main()
