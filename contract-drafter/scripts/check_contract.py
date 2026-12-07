#!/usr/bin/env python3
"""Kiểm tra bản dự thảo hợp đồng (Markdown) trước khi chuyển pháp chế / xuất Word.

Kiểm tra:
 1. Phần đầu: Quốc hiệu, tiêu ngữ, tên hợp đồng, số hợp đồng, căn cứ, thông tin Bên A/Bên B, phần ký.
 2. Đủ các Điều bắt buộc theo loại hợp đồng (--loai mua-ban | dich-vu | nguyen-tac).
 3. Số Điều liên tục, không trùng; mọi tham chiếu "Điều x" (không kèm tên luật) đều tồn tại.
 4. Không còn chỗ điền dạng {...}; cảnh báo chuỗi "....." / "[...]" chưa điền.
 5. Mức phạt vi phạm không vượt ngưỡng (--max-phat, mặc định 8%); phạt theo ngày phải có mức trần.
 6. Ngày tháng tồn tại (dd/mm/yyyy và "ngày .. tháng .. năm ..").
 7. Số tiền bằng số khớp với "Bằng chữ: ..." ngay sau nó.
 8. Bảng hàng hoá: Số lượng x Đơn giá = Thành tiền; dòng Cộng, Thuế GTGT, Tổng cộng khớp;
    tổng cộng của bảng xuất hiện lại trong Điều giá trị / thanh toán.
 9. Tỷ lệ các đợt thanh toán cộng lại bằng 100%.
10. Đếm các điểm đánh dấu [PHÁP CHẾ DUYỆT: ...] (cảnh báo nếu không có).

Cách dùng:
    python check_contract.py hop_dong.md [--loai mua-ban] [--max-phat 8]
Mã thoát 0 = ĐẠT (có thể còn cảnh báo), 1 = có lỗi phải sửa.
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

# Mỗi Điều bắt buộc: (tên hiển thị, các từ khoá chấp nhận trong tiêu đề Điều - viết thường)
REQUIRED = {
    "mua-ban": [
        ("Hàng hoá / đối tượng", ["hàng hoá", "hàng hóa", "đối tượng", "tên hàng"]),
        ("Chất lượng, quy cách", ["chất lượng", "quy cách", "tiêu chuẩn"]),
        ("Giá / giá trị hợp đồng", ["giá"]),
        ("Thanh toán", ["thanh toán"]),
        ("Giao hàng", ["giao hàng", "giao nhận", "vận chuyển"]),
        ("Kiểm tra, nghiệm thu", ["nghiệm thu", "kiểm tra"]),
        ("Bảo hành / hàng không đạt", ["bảo hành", "không đạt", "khiếm khuyết", "không phù hợp"]),
        ("Quyền và nghĩa vụ", ["quyền", "nghĩa vụ", "trách nhiệm của"]),
        ("Phạt vi phạm và bồi thường", ["phạt", "bồi thường"]),
        ("Bất khả kháng", ["bất khả kháng"]),
        ("Tạm ngừng / chấm dứt", ["chấm dứt", "huỷ bỏ", "hủy bỏ"]),
        ("Giải quyết tranh chấp", ["tranh chấp"]),
        ("Điều khoản chung / hiệu lực", ["điều khoản chung", "hiệu lực", "điều khoản thi hành"]),
    ],
    "dich-vu": [
        ("Phạm vi dịch vụ", ["phạm vi", "nội dung dịch vụ", "dịch vụ"]),
        ("Tiêu chuẩn, chất lượng dịch vụ", ["chất lượng", "tiêu chuẩn", "cam kết"]),
        ("Giá / phí dịch vụ", ["giá", "phí"]),
        ("Thanh toán", ["thanh toán"]),
        ("Thời hạn, tiến độ", ["thời hạn", "tiến độ", "thời gian"]),
        ("Nghiệm thu", ["nghiệm thu"]),
        ("Quyền và nghĩa vụ", ["quyền", "nghĩa vụ", "trách nhiệm của"]),
        ("Bảo mật", ["bảo mật"]),
        ("Phạt vi phạm và bồi thường", ["phạt", "bồi thường"]),
        ("Bất khả kháng", ["bất khả kháng"]),
        ("Tạm ngừng / chấm dứt", ["chấm dứt", "huỷ bỏ", "hủy bỏ"]),
        ("Giải quyết tranh chấp", ["tranh chấp"]),
        ("Điều khoản chung / hiệu lực", ["điều khoản chung", "hiệu lực", "điều khoản thi hành"]),
    ],
    "nguyen-tac": [
        ("Phạm vi, hàng hoá", ["phạm vi", "hàng hoá", "hàng hóa", "đối tượng"]),
        ("Đặt hàng / đơn hàng", ["đặt hàng", "đơn hàng"]),
        ("Giá và điều chỉnh giá", ["giá"]),
        ("Thanh toán", ["thanh toán"]),
        ("Giao hàng", ["giao hàng", "giao nhận"]),
        ("Chất lượng, nghiệm thu", ["chất lượng", "nghiệm thu", "kiểm tra"]),
        ("Quyền và nghĩa vụ", ["quyền", "nghĩa vụ", "trách nhiệm của"]),
        ("Phạt vi phạm và bồi thường", ["phạt", "bồi thường"]),
        ("Bất khả kháng", ["bất khả kháng"]),
        ("Thời hạn, chấm dứt", ["chấm dứt", "thời hạn"]),
        ("Giải quyết tranh chấp", ["tranh chấp"]),
        ("Điều khoản chung / hiệu lực", ["điều khoản chung", "hiệu lực", "điều khoản thi hành"]),
    ],
}

HEADER_CHECKS = [
    ("Quốc hiệu", r"CỘNG HO[ÀA] X[ÃA] HỘI CHỦ NGHĨA VIỆT NAM"),
    ("Tiêu ngữ", r"Độc lập\s*[-–]\s*Tự do\s*[-–]\s*Hạnh phúc"),
    ("Tên hợp đồng", r"^#\s+HỢP ĐỒNG"),
    ("Số hợp đồng", r"^\s*\**Số\s*:"),
    ("Căn cứ", r"Căn cứ"),
    ("Thông tin Bên A", r"BÊN A|Bên A\b"),
    ("Thông tin Bên B", r"BÊN B|Bên B\b"),
    ("Phần ký Bên A", r"ĐẠI DIỆN BÊN A"),
    ("Phần ký Bên B", r"ĐẠI DIỆN BÊN B"),
]

ARTICLE_RE = re.compile(r"^#{1,4}\s*\**\s*Điều\s+(\d+)\s*[.:\-–]?\s*(.*?)\**\s*$", re.M)
LAW_WORDS = re.compile(r"^[^.;\n]{0,25}?(Luật|Bộ luật|Nghị định|Thông tư|BLDS|LTM|Nghị quyết|Quyết định)", re.I)

# ---------- đọc chữ số tiếng Việt ----------
WORD_DIGIT = {"không": 0, "một": 1, "mốt": 1, "hai": 2, "ba": 3, "bốn": 4, "tư": 4, "năm": 5, "lăm": 5,
              "nhăm": 5, "sáu": 6, "bảy": 7, "bẩy": 7, "tám": 8, "chín": 9}
SCALES = {"nghìn": 10 ** 3, "ngàn": 10 ** 3, "triệu": 10 ** 6, "tỷ": 10 ** 9, "tỉ": 10 ** 9}
FILLER = {"linh", "lẻ", "đồng", "chẵn", "việt", "nam", "vnđ", "vnd", "và", "le"}


def chu_thanh_so(text):
    """'Bốn tỷ hai trăm mười bảy triệu bốn trăm nghìn đồng' -> 4217400000. Trả None nếu không đọc được."""
    toks = re.findall(r"[^\W\d_]+", text.lower())
    total, section, last, seen = 0, 0, None, False
    for t in toks:
        if t in FILLER:
            continue
        if t in WORD_DIGIT:
            if last is not None:  # hai số liền nhau: "năm" sau "mươi" đã xử lý, ở đây là lỗi đọc
                section += last
            last = WORD_DIGIT[t]
            seen = True
        elif t == "mười":
            section += 10
            seen = True
        elif t == "mươi":
            section += (last or 1) * 10
            last = None
        elif t == "trăm":
            section += (last if last is not None else 1) * 100
            last = None
        elif t in SCALES:
            chunk = section + (last or 0)
            if chunk == 0 and total == 0:
                chunk = 1
            s = SCALES[t]
            if s == 10 ** 9:
                low = total % 10 ** 9
                total = total - low + (low + chunk) * s
            else:
                total += chunk * s
            section, last = 0, None
            seen = True
        else:
            continue
    if not seen:
        return None
    return total + section + (last or 0)


def to_int(s):
    s = s.strip().replace(" ", "")
    if not s:
        return None
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", s):
        s = s.replace(".", "").split(",")[0]
    elif re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", s):
        s = s.replace(",", "").split(".")[0]
    elif re.fullmatch(r"\d+([.,]\d+)?", s):
        s = re.split(r"[.,]", s)[0] if not re.fullmatch(r"\d+", s) else s
    else:
        return None
    return int(s)


def to_float(s):
    s = s.strip().replace(" ", "")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", s):
        return float(s.replace(".", "").replace(",", "."))
    try:
        return float(s.replace(",", "."))
    except ValueError:
        return None


def strip_md(s):
    return re.sub(r"[*_`]", "", s).strip()


def table_blocks(lines):
    blocks, cur = [], []
    for ln in lines:
        if ln.strip().startswith("|"):
            cur.append(ln)
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    out = []
    for b in blocks:
        rows = [[strip_md(c) for c in r.strip().strip("|").split("|")] for r in b]
        if len(rows) >= 2 and re.fullmatch(r"[\s:|-]+", b[1]):
            out.append((rows[0], rows[2:]))
    return out


def col(header, *keys):
    for i, h in enumerate(header):
        if any(k in h.lower() for k in keys):
            return i
    return None


def check_goods_table(text, errors, warnings, notes):
    for header, rows in table_blocks(text.splitlines()):
        i_q, i_p, i_a = col(header, "số lượng"), col(header, "đơn giá"), col(header, "thành tiền")
        if None in (i_q, i_p, i_a):
            continue
        subtotal_calc, subtotal_row, vat_row, total_row, vat_rate = 0, None, None, None, None
        for r in rows:
            if len(r) <= max(i_q, i_p, i_a):
                continue
            label = " ".join(r[:i_q]).lower()
            amt = to_int(r[i_a])
            q, p = to_float(r[i_q]), to_float(r[i_p])
            if q is not None and p is not None and amt is not None:
                if abs(q * p - amt) > 1:
                    errors.append(f"Bảng hàng hoá: {q:g} x {p:g} = {q * p:,.0f} nhưng Thành tiền ghi {r[i_a]}".replace(",", "."))
                subtotal_calc += amt
            elif amt is not None:
                if "thuế" in label or "vat" in label or "gtgt" in label:
                    vat_row = amt
                    m = re.search(r"(\d+(?:[.,]\d+)?)\s*%", " ".join(r))
                    vat_rate = to_float(m.group(1)) if m else None
                elif "tổng" in label:
                    total_row = amt
                elif "cộng" in label:
                    subtotal_row = amt
        if subtotal_row is not None and subtotal_row != subtotal_calc:
            errors.append(f"Bảng hàng hoá: dòng Cộng {subtotal_row:,} khác tổng các dòng {subtotal_calc:,}".replace(",", "."))
        base = subtotal_row if subtotal_row is not None else subtotal_calc
        if vat_row is not None and vat_rate is not None and abs(base * vat_rate / 100 - vat_row) > 1:
            errors.append(f"Bảng hàng hoá: thuế GTGT {vat_rate:g}% của {base:,} phải là {round(base * vat_rate / 100):,}, đang ghi {vat_row:,}".replace(",", "."))
        if total_row is not None:
            expect = base + (vat_row or 0)
            if total_row != expect:
                errors.append(f"Bảng hàng hoá: dòng Tổng cộng {total_row:,} khác {expect:,}".replace(",", "."))
            shown = f"{total_row:,}".replace(",", ".")
            if text.count(shown) < 2:
                warnings.append(f"Tổng cộng bảng hàng hoá ({shown}) không được nhắc lại ở Điều giá trị / thanh toán.")
            notes.append(f"Bảng hàng hoá: {len(rows)} dòng, tổng cộng {shown}")


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="Bản dự thảo hợp đồng .md")
    ap.add_argument("--loai", choices=sorted(REQUIRED), default="mua-ban", help="Loại hợp đồng (mặc định mua-ban)")
    ap.add_argument("--max-phat", type=float, default=8.0,
                    help="Ngưỡng %% phạt vi phạm tối đa (mặc định 8 theo Luật Thương mại 2005; đổi theo hướng dẫn pháp chế)")
    args = ap.parse_args()

    text = Path(args.file).read_text(encoding="utf-8-sig")
    plain = strip_md(text)
    errors, warnings, notes = [], [], []

    # 1. Phần đầu và phần ký
    for name, pat in HEADER_CHECKS:
        if not re.search(pat, text, re.M):
            errors.append(f"Thiếu {name}")

    # 2-3. Các Điều
    arts = [(int(n), strip_md(t)) for n, t in ARTICLE_RE.findall(text)]
    nums = [n for n, _ in arts]
    if not arts:
        errors.append("Không tìm thấy Điều nào (tiêu đề dạng '## Điều 1. Tên điều').")
    else:
        if nums != list(range(1, len(nums) + 1)):
            errors.append(f"Số Điều không liên tục hoặc bị trùng: {nums}")
        titles = [t.lower() for _, t in arts]
        for name, keys in REQUIRED[args.loai]:
            if not any(any(k in t for k in keys) for t in titles):
                errors.append(f"Thiếu Điều bắt buộc: {name}")
        notes.append(f"{len(arts)} Điều: " + "; ".join(f"{n}. {t}" for n, t in arts))
    for m in re.finditer(r"Điều\s+(\d+)\b", plain):
        if LAW_WORDS.match(plain[m.end():m.end() + 40]):
            continue
        if int(m.group(1)) not in nums and nums:
            ctx = plain[max(0, m.start() - 30):m.end() + 20].replace("\n", " ")
            errors.append(f"Tham chiếu tới Điều {m.group(1)} không tồn tại: '...{ctx}...'")

    # 4. Chỗ trống
    holes = re.findall(r"\{[^{}\n]{1,80}\}", text)
    if holes:
        errors.append(f"Còn {len(holes)} chỗ điền chưa thay: {', '.join(sorted(set(holes))[:5])}")
    if re.search(r"\.{5,}|…{2,}|\[\.\.\.\]", text):
        warnings.append("Còn chuỗi '.....' hoặc '[...]' - kiểm tra có phải chỗ trống chưa điền không.")

    # 5. Mức phạt
    sentences = re.split(r"(?<=[.;:])\s+|\n", plain)
    for s in sentences:
        low = s.lower()
        if "phạt" not in low:
            continue
        pcts = [to_float(p) for p in re.findall(r"(\d+(?:[.,]\d+)?)\s*%", s)]
        pcts = [p for p in pcts if p is not None]
        for p in pcts:
            if p > args.max_phat:
                errors.append(f"Mức phạt {p:g}% vượt ngưỡng {args.max_phat:g}%: '{s.strip()[:120]}'")
        if pcts and re.search(r"mỗi ngày|/\s*ngày|mỗi tuần|/\s*tuần", low) and not re.search(r"tối đa|không vượt quá|không quá|tổng mức phạt", low):
            warnings.append(f"Phạt theo ngày/tuần nhưng câu không nêu mức trần: '{s.strip()[:120]}'")

    # 6. Ngày tháng
    for d, mth, y in re.findall(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", plain):
        try:
            datetime(int(y), int(mth), int(d))
        except ValueError:
            errors.append(f"Ngày không tồn tại: {d}/{mth}/{y}")
    for d, mth, y in re.findall(r"ngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})\s+năm\s+(\d{4})", plain, re.I):
        try:
            datetime(int(y), int(mth), int(d))
        except ValueError:
            errors.append(f"Ngày không tồn tại: ngày {d} tháng {mth} năm {y}")

    # 7. Số tiền và bằng chữ
    n_words = 0
    for m in re.finditer(r"Bằng chữ\s*:\s*([^)\n|]+)", plain, re.I):
        before = plain[max(0, m.start() - 160):m.start()]
        nums_before = re.findall(r"\d{1,3}(?:[.,]\d{3})+|\d{4,}", before)
        words_val = chu_thanh_so(m.group(1))
        n_words += 1
        if not nums_before or words_val is None:
            warnings.append(f"Không đối chiếu được 'Bằng chữ: {m.group(1).strip()[:60]}'")
            continue
        num_val = to_int(nums_before[-1])
        if num_val != words_val:
            errors.append(f"Số tiền {nums_before[-1]} không khớp bằng chữ '{m.group(1).strip()}' (= {words_val:,})".replace(",", "."))
    if n_words == 0:
        warnings.append("Không có số tiền nào ghi 'Bằng chữ' - giá trị hợp đồng nên ghi cả bằng số và bằng chữ.")

    # 8. Bảng hàng hoá
    if args.loai in ("mua-ban", "nguyen-tac"):
        check_goods_table(text, errors, warnings, notes)

    # 9. Tỷ lệ các đợt thanh toán
    for header, rows in table_blocks(text.splitlines()):
        i_pct = col(header, "tỷ lệ")
        i_dot = col(header, "đợt")
        if i_pct is None or i_dot is None:
            continue
        vals = []
        for r in rows:
            if i_pct < len(r) and r[i_dot].strip() and re.match(r"\d", r[i_dot].strip()):
                v = to_float(r[i_pct].replace("%", ""))
                if v is not None:
                    vals.append(v)
        if vals and abs(sum(vals) - 100) > 1e-6:
            errors.append(f"Tổng tỷ lệ các đợt thanh toán là {sum(vals):g}%, phải bằng 100%.")
        elif vals:
            notes.append(f"Lịch thanh toán: {len(vals)} đợt, tổng 100%")

    # 10. Điểm cần pháp chế duyệt
    marks = re.findall(r"\[PHÁP CHẾ DUYỆT[^\]]*\]", text)
    if marks:
        notes.append(f"{len(marks)} điểm đánh dấu [PHÁP CHẾ DUYỆT]")
    else:
        warnings.append("Không có điểm đánh dấu [PHÁP CHẾ DUYỆT: ...] nào - bản dự thảo nên chỉ rõ chỗ pháp chế phải xem.")

    for n in notes:
        print("THÔNG TIN:", n)
    for w in warnings:
        print("CẢNH BÁO:", w)
    for e in errors:
        print("LỖI:", e)
    if errors:
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi, {len(warnings)} cảnh báo)")
        return 1
    print(f"\nKết quả: ĐẠT ({len(warnings)} cảnh báo)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
