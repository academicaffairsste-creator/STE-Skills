#!/usr/bin/env python3
"""Kiểm tra báo cáo rà soát hợp đồng (markdown) theo mẫu assets/bao-cao-ra-soat-template.md.

Kiểm tra:
1. Đủ 9 mục bắt buộc; không còn chỗ trống {...} của mẫu.
2. Bảng rà soát (mục 3) phủ đủ 14 nhóm cố định; mỗi dòng có mức Đỏ / Vàng / Xanh;
   dòng Đỏ/Vàng phải trỏ tới redline (R1, R2...) có thật ở mục 4.
3. Mỗi redline ở mục 4 có đủ: Câu cũ, Câu đề xuất, Lý do, Phương án dự phòng, Ưu tiên
   (Bắt buộc sửa / Nên sửa / Có thể nhượng bộ); câu đề xuất khác câu cũ.
4. Mọi redline "Bắt buộc sửa" có trong bảng Ưu tiên đàm phán (mục 7).
5. Tóm tắt cho người ký (mục 2) có "Kết luận", không quá --max-summary-words từ (mặc định 400,
   khoảng 1 trang), và số cờ Đỏ/Vàng/Xanh khớp với bảng mục 3.
6. Mục Lưu ý pháp lý nhắc pháp chế và câu "đối chiếu văn bản hiện hành".
7. Với --contract: mọi "Điều x" / "Điều x.y" ở cột Điều khoản (mục 3) và tiêu đề redline phải có
   trong hợp đồng; số lỗi nhất quán script trích xuất phát hiện phải được ghi đủ ở mục 6.

Cách dùng:
    python check_review.py bao_cao.md
    python check_review.py bao_cao.md --contract hop_dong.docx

Mã thoát: 0 = đạt, 1 = có lỗi.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

SECTIONS = [
    "Thông tin rà soát", "Tóm tắt cho người ký", "Bảng rà soát theo danh mục",
    "Đề xuất sửa đổi", "Điều khoản còn thiếu", "Kiểm tra nhất quán",
    "Ưu tiên đàm phán", "Việc cần làm trước khi ký", "Lưu ý pháp lý",
]
GROUPS = {
    "Thanh toán": "thanh toán", "Phạt vi phạm": "phạt", "Bồi thường thiệt hại": "bồi thường",
    "Giới hạn trách nhiệm": "giới hạn trách nhiệm", "Thời hạn và chấm dứt": "chấm dứt",
    "Gia hạn tự động và điều chỉnh giá": "gia hạn", "Phạm vi công việc, giao hàng, tiến độ": "phạm vi",
    "Nghiệm thu": "nghiệm thu", "Bảo hành và chất lượng": "bảo hành", "Bảo mật và dữ liệu": "bảo mật",
    "Sở hữu trí tuệ": "sở hữu trí tuệ", "Bất khả kháng": "bất khả kháng",
    "Chuyển nhượng, thầu phụ, bên thứ ba": "chuyển nhượng",
    "Luật áp dụng và giải quyết tranh chấp": "tranh chấp",
}
FIELDS = ["Câu cũ", "Câu đề xuất", "Lý do", "Phương án dự phòng", "Ưu tiên"]
PRIORITIES = ["Bắt buộc sửa", "Nên sửa", "Có thể nhượng bộ"]
LEVELS = ["Đỏ", "Vàng", "Xanh"]


def section(text, title):
    m = re.search(rf"^##\s[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def table(block):
    rows = [l.strip() for l in (block or "").splitlines() if l.strip().startswith("|")]
    if len(rows) < 2:
        return None, []
    split = lambda r: [c.strip() for c in r.strip("|").split("|")]
    return split(rows[0]), [split(r) for r in rows[2:]]


def col(header, name):
    for i, h in enumerate(header):
        if name.lower() in h.lower():
            return i
    return None


def level_of(cell):
    found = [l for l in LEVELS if l in cell]
    return found[0] if len(found) == 1 else None


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report", help="Báo cáo rà soát .md")
    ap.add_argument("--contract", help="Hợp đồng gốc (.docx/.txt/.md) để đối chiếu số Điều và lỗi nhất quán")
    ap.add_argument("--max-summary-words", type=int, default=400)
    args = ap.parse_args()

    text = Path(args.report).read_text(encoding="utf-8-sig")
    errors, warnings = [], []

    for s in SECTIONS:
        if section(text, s) is None:
            errors.append(f"Thiếu mục bắt buộc: {s}")
    left = re.findall(r"\{[^{}\n]{1,80}\}", text)
    if left:
        errors.append(f"Còn {len(left)} chỗ trống của mẫu chưa điền, ví dụ: {left[0]}")

    # ---- Mục 4: redline
    red_block = section(text, "Đề xuất sửa đổi") or ""
    redlines = {}
    for m in re.finditer(r"^###\s+(R\d+)\.\s*(.*?)\n(.*?)(?=^###\s|\Z)", red_block, re.S | re.M):
        rid, head, body = m.group(1), m.group(2), m.group(3)
        fields = {}
        for f in FIELDS:
            fm = re.search(rf"^\s*[-*]\s*\*\*{re.escape(f)}:?\*\*:?[ \t]*(\S.*)$", body, re.M)
            fields[f] = fm.group(1).strip() if fm else ""
            if not fields[f]:
                errors.append(f"{rid}: thiếu hoặc để trống '{f}'.")
        if fields["Ưu tiên"] and not any(p in fields["Ưu tiên"] for p in PRIORITIES):
            errors.append(f"{rid}: ưu tiên '{fields['Ưu tiên']}' không thuộc: {', '.join(PRIORITIES)}.")
        if fields["Câu cũ"] and fields["Câu cũ"].strip('" ') == fields["Câu đề xuất"].strip('" '):
            errors.append(f"{rid}: câu đề xuất giống hệt câu cũ.")
        if level_of(head) not in ("Đỏ", "Vàng"):
            errors.append(f"{rid}: tiêu đề phải ghi mức (🔴 Đỏ) hoặc (🟡 Vàng).")
        redlines[rid] = {"head": head, **fields}
    if section(text, "Đề xuất sửa đổi") is not None and not redlines:
        warnings.append("Mục Đề xuất sửa đổi không có redline nào (dạng '### R1. Điều x - ...').")

    # ---- Mục 3: bảng rà soát
    header, rows = table(section(text, "Bảng rà soát theo danh mục"))
    counts = {l: 0 for l in LEVELS}
    clause_refs = []
    if header is None:
        errors.append("Mục 3 không có bảng rà soát.")
    else:
        i_g, i_c, i_l, i_r = col(header, "Nhóm"), col(header, "Điều khoản"), col(header, "Mức"), col(header, "Redline")
        if None in (i_g, i_c, i_l, i_r):
            errors.append("Bảng mục 3 phải có các cột: Nhóm, Điều khoản, Mức, Redline.")
        else:
            seen = set()
            for n, r in enumerate(rows, 1):
                if len(r) <= max(i_g, i_c, i_l, i_r):
                    errors.append(f"Bảng mục 3, dòng {n}: thiếu ô.")
                    continue
                g = r[i_g].lower()
                for name, key in GROUPS.items():
                    if key in g:
                        seen.add(name)
                lv = level_of(r[i_l])
                if lv is None:
                    errors.append(f"Bảng mục 3, dòng {n} ({r[i_g]}): mức phải là đúng một trong Đỏ / Vàng / Xanh.")
                    continue
                counts[lv] += 1
                clause_refs.append(r[i_c])
                if lv in ("Đỏ", "Vàng"):
                    ids = re.findall(r"R\d+", r[i_r])
                    if not ids:
                        errors.append(f"Bảng mục 3, dòng {n} ({r[i_g]}): mức {lv} nhưng chưa có redline.")
                    for rid in ids:
                        if rid not in redlines:
                            errors.append(f"Bảng mục 3, dòng {n}: trỏ tới {rid} nhưng mục 4 không có {rid}.")
            for name in GROUPS:
                if name not in seen:
                    errors.append(f"Bảng mục 3 thiếu nhóm cố định: {name}.")

    # ---- Mục 2: tóm tắt cho người ký
    summ = section(text, "Tóm tắt cho người ký") or ""
    if "Kết luận" not in summ:
        errors.append("Tóm tắt cho người ký thiếu dòng 'Kết luận'.")
    words = len(re.findall(r"\w+", summ))
    if words > args.max_summary_words:
        errors.append(f"Tóm tắt cho người ký dài {words} từ (tối đa {args.max_summary_words}, khoảng 1 trang).")
    for lv in LEVELS:
        m = re.search(rf"{lv}\s*:\s*(\d+)", summ)
        if m and header is not None and int(m.group(1)) != counts[lv]:
            errors.append(f"Tóm tắt ghi {lv}: {m.group(1)} nhưng bảng mục 3 có {counts[lv]} dòng {lv}.")
        elif not m:
            warnings.append(f"Tóm tắt chưa ghi số cờ {lv}.")

    # ---- Mục 7: ưu tiên đàm phán
    prio = section(text, "Ưu tiên đàm phán") or ""
    for rid, r in redlines.items():
        if "Bắt buộc sửa" in r["Ưu tiên"] and not re.search(rf"\b{rid}\b", prio):
            errors.append(f"{rid} là 'Bắt buộc sửa' nhưng không có trong mục Ưu tiên đàm phán.")

    # ---- Mục 9: lưu ý pháp lý
    legal = (section(text, "Lưu ý pháp lý") or "").lower()
    if "pháp chế" not in legal and "luật sư" not in legal:
        errors.append("Mục Lưu ý pháp lý phải nhắc pháp chế / luật sư duyệt.")
    if "đối chiếu văn bản hiện hành" not in legal:
        errors.append("Mục Lưu ý pháp lý thiếu câu 'đối chiếu văn bản hiện hành'.")

    # ---- Đối chiếu hợp đồng
    if args.contract:
        from extract_contract import analyze
        _, res = analyze(args.contract, 8.0)
        arts = {a["so"]: set(a["khoan"]) for a in res["dieu"]}
        refs = clause_refs + [r["head"] for r in redlines.values()]
        for ref in refs:
            for m in re.finditer(r"Điều\s+(\d+)(?:\.(\d+))?", ref):
                a = int(m.group(1))
                k = int(m.group(2)) if m.group(2) else None
                if a not in arts:
                    errors.append(f"Báo cáo nhắc '{m.group(0)}' nhưng hợp đồng không có Điều {a}.")
                elif k and arts[a] and k not in arts[a]:
                    errors.append(f"Báo cáo nhắc '{m.group(0)}' nhưng Điều {a} không có khoản {k}.")
        _, crow = table(section(text, "Kiểm tra nhất quán"))
        crow = [r for r in crow if r and not r[0].startswith("Không có")]
        if len(crow) < len(res["loi"]):
            errors.append(f"Script trích xuất phát hiện {len(res['loi'])} lỗi nhất quán nhưng mục Kiểm tra nhất quán chỉ có {len(crow)} dòng.")

    for w in warnings:
        print("CẢNH BÁO:", w)
    if errors:
        for e in errors:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi)")
        sys.exit(1)
    print(f"Kết quả: ĐẠT ({len(redlines)} redline; Đỏ {counts['Đỏ']}, Vàng {counts['Vàng']}, Xanh {counts['Xanh']})")


if __name__ == "__main__":
    main()
