#!/usr/bin/env python3
"""Kiểm tra một quy trình chuẩn (SOP) dạng Markdown theo mẫu assets/sop-template.md.

Kiểm tra:
 1. Đủ 14 mục bắt buộc; không còn chỗ trống dạng {...} của mẫu.
 2. Thông tin tài liệu có Người phê duyệt và Ngày hiệu lực (dd/mm/yyyy hoặc "Chưa xác định").
 3. Bảng các bước: mã bước liên tục B1, B2...; mỗi bước có Người làm, Thời gian tối đa
    (số + đơn vị: phút/giờ/ngày/ngày làm việc/tuần), Kết quả đầu ra, và cột Tiếp theo hợp lệ.
 4. Bảng RACI: mỗi bước có đúng 1 chữ A và ít nhất 1 chữ R; Người làm của bước là một
    vai trò (cột) trong bảng RACI và được đánh R (hoặc A) ở bước đó.
 5. Điểm quyết định: có nhánh thì phải có ít nhất 1 điểm quyết định; mỗi điểm quyết định
    nằm ở bước có thật, có nhánh Có/Không trỏ tới bước có thật hoặc "Kết thúc",
    và được một bước trỏ tới.
 6. Mọi bước và điểm quyết định đi tới được từ B1; quy trình có điểm Kết thúc.
 7. Sơ đồ Mermaid: có khối ```mermaid```, số nút bước khớp số bước, đủ nút quyết định,
    có đủ các mũi tên theo cột Tiếp theo và bảng Điểm quyết định.
 8. KPI có chỉ tiêu; Lịch sử phiên bản có ít nhất 1 dòng.
 9. Có "Chưa rõ" / "Chưa xác định" / "(giả định)" / "(cần nghe lại)" thì mục Điểm cần xác nhận không được để "Không có".

Cách dùng:
    python check_sop.py sop.md
Mã thoát 0 = đạt, 1 = có lỗi.
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

REQUIRED = [
    "Thông tin tài liệu",
    "Mục đích",
    "Phạm vi",
    "Định nghĩa",
    "Vai trò và trách nhiệm",
    "Đầu vào và đầu ra",
    "Các bước thực hiện",
    "Điểm quyết định",
    "Ngoại lệ",
    "Sơ đồ quy trình",
    "KPI",
    "Biểu mẫu kèm theo",
    "Lịch sử phiên bản",
    "Điểm cần xác nhận",
]
UNCERTAIN = ("Chưa rõ", "Chưa xác định", "(giả định)", "(cần nghe lại)")
TIME_RE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(phút|giờ|tiếng|ngày làm việc|ngày|tuần)", re.I)
STEP_ID = re.compile(r"^B(\d+)$")
DEC_ID = re.compile(r"^D(\d+)$")
END_WORDS = ("kết thúc",)
EMPTY = ("", "-", "?", "…", "...")


def section(text, title):
    m = re.search(rf"^#+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^#{{1,2}} |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def tables(block):
    """Trả về danh sách bảng (header, rows) trong một khối văn bản."""
    out, cur = [], []
    for line in block.splitlines() + [""]:
        s = line.strip()
        if s.startswith("|"):
            cur.append(s)
        else:
            if len(cur) >= 2:
                header = [c.strip() for c in cur[0].strip("|").split("|")]
                rows = [[c.strip() for c in r.strip("|").split("|")] for r in cur[2:]]
                out.append((header, rows))
            cur = []
    return out


def first_table(block):
    t = tables(block)
    return t[0] if t else (None, [])


def col(header, *names):
    for i, h in enumerate(header):
        hl = h.lower()
        if any(n in hl for n in names):
            return i
    return None


def cell(row, i):
    return row[i].strip() if i is not None and i < len(row) else ""


def plain(s):
    return re.sub(r"[*_`]", "", s).strip()


def targets(value):
    """Tách các đích trong một ô: 'B3', 'D1', 'Kết thúc', 'B4, B5'."""
    v = plain(value)
    found = re.findall(r"\b([BD]\d+)\b", v)
    if any(w in v.lower() for w in END_WORDS):
        found.append("END")
    return found


def to_hours(text):
    m = TIME_RE.search(text)
    if not m:
        return None
    n = float(m.group(1).replace(",", "."))
    unit = m.group(2).lower()
    return n * {"phút": 1 / 60, "giờ": 1, "tiếng": 1, "ngày làm việc": 8, "ngày": 24, "tuần": 168}[unit]


def mermaid_info(text):
    m = re.search(r"```mermaid\s*\n(.*?)```", text, re.S)
    if not m:
        return None
    code = m.group(1)
    nodes, edges, subgraphs = set(), set(), 0
    for raw in code.splitlines():
        line = raw.strip()
        if not line or line.startswith("%%"):
            continue
        if line.startswith("subgraph"):
            subgraphs += 1
            continue
        # bỏ nhãn trong hình nút để dễ tách: A["..."], A{"..."}, A(["..."])
        simple = re.sub(r'(\w)\s*(\(\[|\[\[|\[|\{\{|\{|\(\(|\()\s*"[^"]*"\s*(\]\)|\]\]|\]|\}\}|\}|\)\)|\))', r"\1", line)
        simple = re.sub(r"(\w)\s*(\[|\{|\()[^\]\}\)]*(\]|\}|\))", r"\1", simple)
        simple = re.sub(r"--\s*[^->|]+?\s*-->", "-->", simple)  # A -- Có --> B
        simple = re.sub(r"-->\s*\|[^|]*\|", "-->", simple)  # A -->|Có| B
        simple = re.sub(r"-\.->|==>|---", "-->", simple)
        parts = [p.strip() for p in simple.split("-->")]
        ids = []
        for p in parts:
            mm = re.match(r"^([A-Za-z_]\w*)", p)
            ids.append(mm.group(1) if mm else None)
        for nid in ids:
            if nid:
                nodes.add(nid)
        for a, b in zip(ids, ids[1:]):
            if a and b:
                edges.add((a, b))
    first = next((l.strip() for l in code.splitlines() if l.strip()), "")
    return {"first": first, "nodes": nodes, "edges": edges, "subgraphs": subgraphs}


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Kiểm tra SOP Markdown theo mẫu của skill sop-writer.")
    ap.add_argument("file", help="File SOP dạng .md")
    args = ap.parse_args()
    text = Path(args.file).read_text(encoding="utf-8")
    errors, warnings = [], []

    # 1. Mục bắt buộc + chỗ trống
    for title in REQUIRED:
        if not re.search(rf"^#+[^\n]*{re.escape(title)}", text, re.M):
            errors.append(f"Thiếu mục bắt buộc: {title}")
    leftovers = re.findall(r"\{[^{}\n]{1,60}\}", re.sub(r"```mermaid.*?```", "", text, flags=re.S))
    if leftovers:
        errors.append(f"Còn {len(leftovers)} chỗ trống của mẫu chưa điền, ví dụ: {leftovers[0]}")

    # 2. Thông tin tài liệu
    info = section(text, "Thông tin tài liệu")
    for key in ("Người phê duyệt", "Ngày hiệu lực", "Chủ quy trình"):
        m = re.search(rf"\|\s*\**{key}\**\s*\|\s*([^|\n]*)\|", info)
        if not m or plain(m.group(1)) in EMPTY:
            errors.append(f"Thông tin tài liệu thiếu '{key}'.")
        elif key == "Ngày hiệu lực":
            v = plain(m.group(1))
            if not v.startswith("Chưa xác định"):
                try:
                    datetime.strptime(v.split()[0], "%d/%m/%Y")
                except ValueError:
                    errors.append(f"Ngày hiệu lực '{v}' không đúng dạng dd/mm/yyyy hoặc 'Chưa xác định'.")

    # 3. Bảng các bước
    header, rows = first_table(section(text, "Các bước thực hiện"))
    steps = {}
    order = []
    if header is None:
        errors.append("Mục Các bước thực hiện không có bảng.")
    else:
        i_id, i_task = col(header, "bước"), col(header, "việc")
        i_who, i_time = col(header, "người làm", "người thực hiện"), col(header, "thời gian")
        i_out, i_next = col(header, "kết quả", "đầu ra"), col(header, "tiếp theo")
        i_ctrl = col(header, "kiểm soát")
        for name, idx in (("Bước", i_id), ("Việc cần làm", i_task), ("Người làm", i_who),
                          ("Thời gian tối đa", i_time), ("Kết quả đầu ra", i_out), ("Tiếp theo", i_next)):
            if idx is None:
                errors.append(f"Bảng các bước thiếu cột '{name}'.")
        if None not in (i_id, i_task, i_who, i_time, i_out, i_next):
            for n, r in enumerate(rows, 1):
                sid = plain(cell(r, i_id))
                if not STEP_ID.match(sid):
                    errors.append(f"Dòng {n} bảng các bước: mã bước '{sid}' phải dạng B1, B2...")
                    continue
                if sid != f"B{len(order) + 1}":
                    errors.append(f"Mã bước không liên tục: gặp {sid}, mong đợi B{len(order) + 1}.")
                order.append(sid)
                task, who, tm = cell(r, i_task), plain(cell(r, i_who)), cell(r, i_time)
                out, nxt = cell(r, i_out), cell(r, i_next)
                steps[sid] = {"who": who, "next": targets(nxt), "task": task}
                if who in EMPTY:
                    errors.append(f"{sid}: chưa có Người làm.")
                if "," in who or " và " in who or "/" in who:
                    warnings.append(f"{sid}: Người làm '{who}' có nhiều vai trò - nên tách bước để mỗi bước một người làm chính.")
                if to_hours(tm) is None:
                    errors.append(f"{sid}: Thời gian tối đa '{tm}' phải có số + đơn vị (phút/giờ/ngày/ngày làm việc/tuần).")
                if plain(out) in EMPTY or plain(out).lower().startswith("không có"):
                    errors.append(f"{sid}: chưa có Kết quả đầu ra.")
                if not steps[sid]["next"]:
                    errors.append(f"{sid}: cột Tiếp theo phải là mã bước (B..), mã quyết định (D..) hoặc 'Kết thúc'.")
                if len(plain(task).split()) > 30:
                    warnings.append(f"{sid}: Việc cần làm dài {len(plain(task).split())} chữ - đưa chi tiết xuống mục Hướng dẫn chi tiết.")
                if i_ctrl is not None and plain(cell(r, i_ctrl)) in EMPTY:
                    warnings.append(f"{sid}: chưa ghi Điểm kiểm soát (ghi 'Không có' nếu thật sự không cần).")
        if not order:
            errors.append("Bảng các bước không có bước nào.")

    # 4. RACI
    rh, rrows = first_table(section(text, "Vai trò và trách nhiệm"))
    raci_roles = []
    if rh is None:
        errors.append("Mục Vai trò và trách nhiệm không có bảng RACI.")
    else:
        raci_roles = [plain(h) for h in rh[1:]]
        seen = set()
        for r in rrows:
            sid = plain(cell(r, 0))
            m = re.match(r"^(B\d+)", sid)
            if not m:
                continue
            sid = m.group(1)
            seen.add(sid)
            marks = [plain(c).upper().replace(" ", "") for c in r[1:]]
            n_a = sum(1 for c in marks if "A" in c.split("/"))
            n_r = sum(1 for c in marks if "R" in c.split("/"))
            if n_a != 1:
                errors.append(f"RACI {sid}: phải có đúng 1 người chịu trách nhiệm cuối cùng (A), đang có {n_a}.")
            if n_r < 1:
                errors.append(f"RACI {sid}: chưa có người thực hiện (R).")
            if sid in steps:
                who = steps[sid]["who"]
                if who not in raci_roles:
                    errors.append(f"{sid}: Người làm '{who}' không có trong cột vai trò của bảng RACI.")
                else:
                    mark = marks[raci_roles.index(who)] if raci_roles.index(who) < len(marks) else ""
                    if not ({"R", "A"} & set(mark.split("/"))):
                        errors.append(f"{sid}: '{who}' là Người làm nhưng RACI không đánh R/A ở bước này.")
        for sid in order:
            if sid not in seen:
                errors.append(f"RACI thiếu dòng cho bước {sid}.")
        for sid in seen - set(order):
            errors.append(f"RACI có dòng {sid} nhưng bảng các bước không có bước này.")
        for k, role in enumerate(raci_roles):
            used = any(k + 1 < len(r) and plain(r[k + 1]) for r in rrows)
            if not used:
                warnings.append(f"Vai trò '{role}' trong RACI không được giao việc nào.")

    # 5. Điểm quyết định
    dsec = section(text, "Điểm quyết định")
    dh, drows = first_table(dsec)
    decisions = {}
    if dh is not None:
        i_did, i_at = col(dh, "mã"), col(dh, "tại bước")
        i_yes, i_no = col(dh, "nếu có"), col(dh, "nếu không")
        if None in (i_did, i_at, i_yes, i_no):
            errors.append("Bảng Điểm quyết định cần các cột: Mã | Tại bước | Câu hỏi | Nếu Có | Nếu Không.")
        else:
            for r in drows:
                did = plain(cell(r, i_did))
                if not DEC_ID.match(did):
                    continue
                at = plain(cell(r, i_at))
                yes, no = targets(cell(r, i_yes)), targets(cell(r, i_no))
                decisions[did] = {"at": at, "next": yes + no}
                if at not in steps:
                    errors.append(f"{did}: 'Tại bước' = '{at}' không phải bước có trong bảng.")
                if not yes or not no:
                    errors.append(f"{did}: phải ghi rõ đích cho cả nhánh Có và nhánh Không (mã bước hoặc 'Kết thúc').")
    has_branch_word = any(re.search(r"\bnếu\b", plain(s["task"]).lower()) for s in steps.values())
    referenced_d = {t for s in steps.values() for t in s["next"] if t.startswith("D")}
    if (has_branch_word or referenced_d) and not decisions:
        errors.append("Quy trình có nhánh (chữ 'nếu' trong việc cần làm hoặc trỏ tới D..) nhưng chưa có điểm quyết định nào.")
    for d in referenced_d - set(decisions):
        errors.append(f"Cột Tiếp theo trỏ tới {d} nhưng bảng Điểm quyết định không có {d}.")
    for d, info_d in decisions.items():
        if d not in referenced_d:
            errors.append(f"{d} không được bước nào trỏ tới (cột Tiếp theo của bước {info_d['at']} nên ghi {d}).")

    # 6. Đi tới được
    graph = {s: v["next"] for s, v in steps.items()}
    graph.update({d: v["next"] for d, v in decisions.items()})
    for node, nxts in graph.items():
        for t in nxts:
            if t != "END" and t not in graph:
                errors.append(f"{node} trỏ tới {t} nhưng {t} không tồn tại.")
    if order:
        seen, stack = set(), [order[0]]
        while stack:
            x = stack.pop()
            if x in seen:
                continue
            seen.add(x)
            stack.extend(graph.get(x, []))
        for node in graph:
            if node not in seen:
                errors.append(f"{node} không đi tới được từ B1 (kiểm tra cột Tiếp theo).")
        if "END" not in seen:
            errors.append("Quy trình không có điểm 'Kết thúc'.")

    # 7. Mermaid
    mm = mermaid_info(text)
    if mm is None:
        errors.append("Mục Sơ đồ quy trình chưa có khối ```mermaid```.")
    else:
        if not re.match(r"^(flowchart|graph)\b", mm["first"]):
            errors.append("Sơ đồ Mermaid phải bắt đầu bằng 'flowchart' (hoặc 'graph').")
        b_nodes = {n for n in mm["nodes"] if STEP_ID.match(n)}
        d_nodes = {n for n in mm["nodes"] if DEC_ID.match(n)}
        if len(b_nodes) != len(order):
            errors.append(f"Sơ đồ có {len(b_nodes)} nút bước nhưng bảng có {len(order)} bước.")
        for s in order:
            if s not in b_nodes:
                errors.append(f"Sơ đồ thiếu nút {s}.")
        for s in b_nodes - set(order):
            errors.append(f"Sơ đồ có nút {s} không có trong bảng các bước.")
        for d in decisions:
            if d not in d_nodes:
                errors.append(f"Sơ đồ thiếu nút quyết định {d}.")
        for d in d_nodes - set(decisions):
            errors.append(f"Sơ đồ có nút quyết định {d} không có trong bảng Điểm quyết định.")
        for node, nxts in graph.items():
            for t in nxts:
                if t == "END":
                    if not any(a == node and not (STEP_ID.match(b) or DEC_ID.match(b)) for a, b in mm["edges"]):
                        errors.append(f"Sơ đồ thiếu mũi tên từ {node} tới nút Kết thúc.")
                elif (node, t) not in mm["edges"]:
                    errors.append(f"Sơ đồ thiếu mũi tên {node} --> {t}.")
        for a, b in mm["edges"]:
            if a in graph and (STEP_ID.match(b) or DEC_ID.match(b)) and b not in graph[a]:
                warnings.append(f"Sơ đồ có mũi tên {a} --> {b} không khớp cột Tiếp theo/bảng quyết định.")
        if mm["subgraphs"] == 0:
            warnings.append("Sơ đồ chưa nhóm theo người làm (subgraph) - nên chia làn theo vai trò.")

    # 8. KPI + lịch sử phiên bản
    kh, krows = first_table(section(text, "KPI"))
    if kh is None or not krows:
        errors.append("Mục KPI chưa có bảng chỉ số.")
    else:
        i_t = col(kh, "chỉ tiêu", "mục tiêu")
        if i_t is None:
            errors.append("Bảng KPI thiếu cột Chỉ tiêu.")
        else:
            for r in krows:
                if plain(cell(r, i_t)) in EMPTY:
                    errors.append(f"KPI '{cell(r, 0)}' chưa có chỉ tiêu.")
    vh, vrows = first_table(section(text, "Lịch sử phiên bản"))
    if vh is None or not [r for r in vrows if any(plain(c) for c in r)]:
        errors.append("Lịch sử phiên bản chưa có dòng nào.")

    # 9. Điểm cần xác nhận
    confirm = section(text, "Điểm cần xác nhận").strip()
    body = text.replace(confirm, "") if confirm else text
    if any(u in body for u in UNCERTAIN) and (not confirm or confirm.lstrip("- ").startswith("Không có")):
        errors.append("Có 'Chưa rõ'/'Chưa xác định'/'(giả định)' nhưng mục Điểm cần xác nhận đang để trống.")

    # Thống kê
    total = sum(to_hours(cell(r, col(header, "thời gian"))) or 0 for r in rows) if header else 0
    print(f"Số bước: {len(order)} | Điểm quyết định: {len(decisions)} | Vai trò RACI: {len(raci_roles)} "
          f"| Tổng thời gian tối đa nếu đi qua mọi bước: ~{total:.1f} giờ")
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
