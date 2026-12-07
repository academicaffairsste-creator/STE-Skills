#!/usr/bin/env python3
"""Kiểm tra báo cáo tiến độ tuần (markdown) theo mẫu assets/bao-cao-tien-do-template.md.

Kiểm tra:
1. Đủ 7 mục bắt buộc, không còn chỗ trống {…} của mẫu.
2. Trạng thái tổng là Xanh / Vàng / Đỏ và KHÔNG tốt hơn mức tối thiểu tính theo tiêu chí
   (chênh lệch tiến độ, mốc trễ / có nguy cơ trễ, rủi ro - vấn đề mức Cao). Báo cáo "tô hồng" là lỗi;
   báo cáo nghiêm khắc hơn tiêu chí chỉ là cảnh báo (cần giải thích lý do).
3. Mỗi dòng rủi ro/vấn đề có loại, mức độ (Cao/Trung bình/Thấp), hướng xử lý, người phụ trách cụ thể.
4. Mỗi dòng cần khách quyết định có hạn quyết định dd/mm/yyyy và hệ quả nếu trễ.
5. Bảng mốc có trạng thái hợp lệ và % từ 0 đến 100.
6. Có thông tin liên hệ (điện thoại hoặc email); cảnh báo thuật ngữ nội bộ khách khó hiểu và báo cáo quá dài.

Cách dùng:
    python check_status_report.py bao_cao.md [--nguong-vang 5] [--nguong-do 15]
Mã thoát: 0 = ĐẠT, 1 = CHƯA ĐẠT.
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

SECTIONS = [
    ("1", "Tổng quan trạng thái"),
    ("2", "Đã hoàn thành tuần này"),
    ("3", "Kế hoạch tuần tới"),
    ("4", "Mốc quan trọng"),
    ("5", "Rủi ro và vấn đề"),
    ("6", "Cần quý khách quyết định"),
    ("7", "Thông tin liên hệ"),
]
RAG = ["Xanh", "Vàng", "Đỏ"]
LEVELS = {"cao", "trung bình", "thấp"}
MS_STATUS = {"đã xong", "đúng hạn", "có nguy cơ trễ", "trễ"}
EMPTY = {"", "-", "?", "...", "chưa rõ", "chưa xác định", "không có", "n/a"}
VAGUE_OWNER = {"hai bên", "các bên", "cả đội", "cả nhóm", "đội dự án", "bên mình", "chúng tôi", "team", "mọi người"}
JARGON = ["sprint", "backlog", "ticket", "story point", "bug", "deploy", "merge", "commit", "branch", "hotfix",
          "refactor", "staging", "pull request", "task", "dev", "QC", "blocker", "scope creep", "estimate", "PIC"]
DATE_RE = re.compile(r"(\d{1,2}/\d{1,2}/\d{4})")


def section(text, title):
    m = re.search(rf"^##\s+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def tables(block):
    """Trả về danh sách bảng (header, rows) trong một khối."""
    out, cur = [], []
    for line in (block or "").splitlines() + [""]:
        if line.strip().startswith("|"):
            cur.append(line.strip())
        elif cur:
            if len(cur) >= 2:
                split = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
                out.append((split(cur[0]), [split(r) for r in cur[2:]]))
            cur = []
    return out


def col(header, *names):
    for i, h in enumerate(header):
        hl = h.lower()
        if any(n in hl for n in names):
            return i
    return None


def get(row, i):
    return row[i].strip() if i is not None and i < len(row) else ""


def parse_date(s):
    m = DATE_RE.search(s or "")
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1), "%d/%m/%Y").date()
    except ValueError:
        return None


def is_none_block(block):
    body = re.sub(r"^\s*[-*]\s*", "", (block or "").strip())
    return body.lower().startswith("không có")


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Kiểm tra báo cáo tiến độ tuần gửi khách.")
    ap.add_argument("file", help="Báo cáo dạng .md")
    ap.add_argument("--nguong-vang", type=float, default=5, help="Chậm hơn kế hoạch quá N điểm %% thì tối thiểu Vàng")
    ap.add_argument("--nguong-do", type=float, default=15, help="Chậm hơn kế hoạch quá N điểm %% thì Đỏ")
    ap.add_argument("--toi-da-tu", type=int, default=1400, help="Cảnh báo nếu báo cáo dài hơn N từ (mặc định 1400)")
    a = ap.parse_args()
    text = Path(a.file).read_text(encoding="utf-8")
    errors, warnings = [], []

    blocks = {}
    for num, title in SECTIONS:
        b = section(text, title)
        if b is None:
            errors.append(f"Thiếu mục {num}. {title}")
        blocks[title] = b or ""
    left = re.findall(r"\{[^{}\n]{1,80}\}", text)
    if left:
        errors.append(f"Còn {len(left)} chỗ trống của mẫu chưa điền, ví dụ: {left[0]}")

    report_date = None
    m = re.search(r"Ngày báo cáo\s*\|\s*([^|\n]+)", text)
    if m:
        report_date = parse_date(m.group(1))
    if not report_date:
        warnings.append("Không đọc được Ngày báo cáo (dd/mm/yyyy) trong bảng thông tin đầu báo cáo.")

    # ---- trạng thái tổng
    ov = blocks["Tổng quan trạng thái"]
    m = re.search(r"Trạng thái tổng[^\n]*?(Xanh|Vàng|Đỏ)", ov)
    declared = RAG.index(m.group(1)) if m else None
    if declared is None:
        errors.append("Mục 1 phải có dòng 'Trạng thái tổng: Xanh/Vàng/Đỏ'.")

    need, why = 0, []
    actual = re.search(r"Tiến độ thực tế[^|\n]*\|\s*(-?\d+(?:[.,]\d+)?)\s*%", ov)
    plan = re.search(r"Tiến độ kế hoạch[^|\n]*\|\s*(-?\d+(?:[.,]\d+)?)\s*%", ov)
    if actual and plan:
        gap = float(actual.group(1).replace(",", ".")) - float(plan.group(1).replace(",", "."))
        stated = re.search(r"Chênh lệch[^|\n]*\|\s*([-+−]?\s*\d+(?:[.,]\d+)?)", ov)
        if stated:
            sv = float(stated.group(1).replace("−", "-").replace(" ", "").replace(",", "."))
            if abs(abs(sv) - abs(gap)) > 1 or (gap < -1 and sv > 0):
                errors.append(f"Chênh lệch ghi {sv:+g} nhưng thực tế - kế hoạch = {gap:+.0f} điểm %.")
        if gap < -a.nguong_do:
            need = max(need, 2); why.append(f"chậm {abs(gap):.0f} điểm % (> {a.nguong_do:g})")
        elif gap < -a.nguong_vang:
            need = max(need, 1); why.append(f"chậm {abs(gap):.0f} điểm % (> {a.nguong_vang:g})")
    else:
        errors.append("Mục 1 thiếu bảng chỉ số có 'Tiến độ thực tế' và 'Tiến độ kế hoạch' dạng phần trăm.")

    # ---- mốc
    ms_tables = tables(blocks["Mốc quan trọng"])
    if not ms_tables and not is_none_block(blocks["Mốc quan trọng"]):
        errors.append("Mục 4 cần bảng mốc (Mốc | Ngày kế hoạch | Ngày dự kiến/thực tế | % | Trạng thái).")
    for h, rows in ms_tables:
        i_st, i_pct = col(h, "trạng thái"), col(h, "%")
        i_plan, i_fc = col(h, "kế hoạch"), col(h, "dự kiến", "thực tế")
        i_name = col(h, "mốc")
        for r in rows:
            name = get(r, i_name) or "?"
            st = get(r, i_st).lower()
            if st not in MS_STATUS:
                errors.append(f"Mốc '{name}': trạng thái '{get(r, i_st)}' không hợp lệ (Đã xong/Đúng hạn/Có nguy cơ trễ/Trễ).")
            pm = re.search(r"(\d+(?:[.,]\d+)?)", get(r, i_pct))
            if not pm or not 0 <= float(pm.group(1).replace(",", ".")) <= 100:
                errors.append(f"Mốc '{name}': % hoàn thành '{get(r, i_pct)}' không hợp lệ.")
            dp, df = parse_date(get(r, i_plan)), parse_date(get(r, i_fc))
            delay = (df - dp).days if dp and df else 0
            if st != "đã xong" and delay > 7:
                need = max(need, 2); why.append(f"mốc '{name}' dự kiến trễ {delay} ngày (> 7)")
            elif st in ("trễ", "có nguy cơ trễ") or (st != "đã xong" and delay > 0):
                need = max(need, 1)
                why.append(f"mốc '{name}' {st}" if st in ("trễ", "có nguy cơ trễ") else f"mốc '{name}' lùi {delay} ngày")
            if st == "đúng hạn" and delay > 0:
                errors.append(f"Mốc '{name}': ngày dự kiến muộn hơn kế hoạch {delay} ngày nhưng ghi 'Đúng hạn'.")

    # ---- rủi ro / vấn đề
    rk = blocks["Rủi ro và vấn đề"]
    rk_tables = tables(rk)
    n_risk = 0
    if not rk_tables and not is_none_block(rk):
        errors.append("Mục 5 cần bảng rủi ro/vấn đề hoặc ghi 'Không có'.")
    for h, rows in rk_tables:
        i_type, i_lv, i_act = col(h, "loại"), col(h, "mức"), col(h, "hướng xử lý", "xử lý")
        i_own, i_desc, i_due = col(h, "phụ trách"), col(h, "mô tả", "nội dung"), col(h, "hạn")
        for c, nm in ((i_lv, "Mức độ"), (i_act, "Hướng xử lý"), (i_own, "Người phụ trách")):
            if c is None:
                errors.append(f"Bảng rủi ro thiếu cột {nm}.")
        for r in rows:
            n_risk += 1
            d = (get(r, i_desc) or f"dòng {n_risk}")[:50]
            lv = get(r, i_lv).lower()
            if lv not in LEVELS:
                errors.append(f"Rủi ro '{d}': mức độ '{get(r, i_lv)}' phải là Cao/Trung bình/Thấp.")
            if get(r, i_act).lower() in EMPTY:
                errors.append(f"Rủi ro '{d}': chưa có hướng xử lý.")
            if get(r, i_own).lower() in EMPTY or get(r, i_own).lower() in VAGUE_OWNER:
                errors.append(f"Rủi ro '{d}': chưa có người phụ trách cụ thể (ghi một họ tên, không ghi '{get(r, i_own) or 'trống'}').")
            if i_type is not None and get(r, i_type).lower() not in ("rủi ro", "vấn đề"):
                errors.append(f"Rủi ro '{d}': cột Loại phải là 'Rủi ro' hoặc 'Vấn đề'.")
            if i_due is not None and not parse_date(get(r, i_due)):
                warnings.append(f"Rủi ro '{d}': hạn xử lý nên ghi dd/mm/yyyy.")
            if lv == "cao":
                need = max(need, 1); why.append(f"{get(r, i_type).lower() or 'rủi ro'} mức Cao: '{d[:40]}'")

    if declared is not None:
        if declared < need:
            errors.append(f"Trạng thái tổng '{RAG[declared]}' tốt hơn tiêu chí (tối thiểu {RAG[need]} vì: "
                          + "; ".join(why) + "). Không làm mềm tin xấu.")
        elif declared > need:
            warnings.append(f"Trạng thái tổng '{RAG[declared]}' nghiêm khắc hơn tiêu chí ({RAG[need]}): "
                            "đảm bảo phần tóm tắt nêu rõ lý do.")
        if declared >= 1 and n_risk == 0:
            errors.append("Trạng thái Vàng/Đỏ nhưng mục 5 không có rủi ro/vấn đề nào giải thích nguyên nhân.")

    # ---- quyết định
    dc = blocks["Cần quý khách quyết định"]
    dc_tables = tables(dc)
    if not dc_tables and not is_none_block(dc):
        errors.append("Mục 6 cần bảng quyết định hoặc ghi 'Không có'.")
    for h, rows in dc_tables:
        i_due, i_cons = col(h, "hạn"), col(h, "hệ quả")
        i_what = col(h, "nội dung", "quyết định")
        if i_due is None or i_cons is None:
            errors.append("Bảng quyết định thiếu cột Hạn quyết định hoặc Hệ quả nếu trễ.")
            continue
        for k, r in enumerate(rows, 1):
            w = (get(r, i_what) or f"dòng {k}")[:50]
            d = parse_date(get(r, i_due))
            if not d:
                errors.append(f"Quyết định '{w}': chưa có hạn quyết định dạng dd/mm/yyyy.")
            elif report_date and d < report_date:
                warnings.append(f"Quyết định '{w}': hạn {d:%d/%m/%Y} đã qua so với ngày báo cáo - ghi rõ là quá hạn.")
            if get(r, i_cons).lower() in EMPTY:
                errors.append(f"Quyết định '{w}': chưa nêu hệ quả nếu trễ hạn.")
    if declared == 2 and not dc_tables:
        warnings.append("Trạng thái Đỏ nhưng không có quyết định nào cần khách - kiểm tra lại phương án khắc phục.")

    # ---- các mục còn lại
    if not blocks["Đã hoàn thành tuần này"].strip():
        errors.append("Mục 2 trống (ghi 'Không có' nếu tuần này không hoàn thành việc nào).")
    if not blocks["Kế hoạch tuần tới"].strip():
        errors.append("Mục 3 trống.")
    contact = blocks["Thông tin liên hệ"]
    if contact and not (re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", contact) or re.search(r"\d[\d .]{8,}\d", contact)):
        errors.append("Mục 7 cần ít nhất một số điện thoại hoặc email.")

    n_words = len(re.findall(r"\w+", re.sub(r"[|#*-]", " ", text)))
    if n_words > a.toi_da_tu:
        warnings.append(f"Báo cáo dài {n_words} từ (> {a.toi_da_tu}): gộp việc nhỏ, rút gọn cột mô tả để khách đọc nhanh.")

    for j in JARGON:
        hits = re.findall(rf"(?<![\w-]){re.escape(j)}(?![\w-])", text, re.I if j.islower() else 0)
        if hits:
            warnings.append(f"Có thuật ngữ nội bộ '{j}' ({len(hits)} lần) - thay bằng từ khách hiểu "
                            "(xem references/van-phong-bao-cao-khach.md).")

    for w in warnings:
        print("CẢNH BÁO:", w)
    if errors:
        for e in errors:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi)")
        sys.exit(1)
    print(f"Trạng thái tổng theo tiêu chí: tối thiểu {RAG[need]}" + (f" ({'; '.join(why)})" if why else ""))
    print("Kết quả: ĐẠT")


if __name__ == "__main__":
    main()
