#!/usr/bin/env python3
"""Tính bảng chi phí cho proposal: cộng dòng, chiết khấu, thuế GTGT, tổng cộng và số tiền bằng chữ tiếng Việt.

Đầu vào: file CSV (UTF-8) có các cột
    ma, hang_muc, don_vi, so_luong, don_gia
(dòng tiêu đề bắt buộc; số viết 12500000 hoặc 12.500.000). Cột tuỳ chọn: ghi_chu.

Đầu ra: bảng markdown đúng mẫu mục "4. Chi phí" của proposal (in ra màn hình hoặc ghi file -o),
kèm dòng "Bằng chữ: ...". Bảng này dán thẳng vào proposal, script check_proposal.py sẽ tính lại để đối chiếu.

Cách dùng:
    python pricing.py bang_gia.csv [--chiet-khau 8 | --chiet-khau-tien 5000000] [--vat 10 | --vat kct] [-o bang.md]
    python pricing.py --doc-so 136620000        # chỉ đọc số thành chữ
"""
import argparse
import csv
import sys
from pathlib import Path

DIGITS = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
UNITS = ["", " nghìn", " triệu", " tỷ"]


def parse_money(s) -> int:
    s = str(s).strip().replace("đ", "").replace("VNĐ", "").replace("*", "").replace(" ", "")
    neg = s.startswith("-") or s.startswith("(")
    s = s.strip("-()+")
    s = s.replace(".", "").replace(",", "")
    if not s:
        raise ValueError("ô số tiền trống")
    v = int(s)
    return -v if neg else v


def fmt(n: int) -> str:
    s = f"{abs(n):,}".replace(",", ".")
    return ("-" if n < 0 else "") + s


def _read3(n: int, full: bool) -> str:
    """Đọc nhóm 3 chữ số. full=True: đọc cả 'không trăm', 'linh' (nhóm không đứng đầu)."""
    tram, chuc, dv = n // 100, (n // 10) % 10, n % 10
    out = []
    if tram or full:
        out.append(f"{DIGITS[tram]} trăm")
    if chuc == 0:
        if dv and (tram or full):
            out.append("linh")
    elif chuc == 1:
        out.append("mười")
    else:
        out.append(f"{DIGITS[chuc]} mươi")
    if dv:
        if dv == 1 and chuc >= 2:
            out.append("mốt")
        elif dv == 5 and chuc >= 1:
            out.append("lăm")
        else:
            out.append(DIGITS[dv])
    return " ".join(out)


def doc_so(n: int) -> str:
    """Đọc số nguyên thành chữ tiếng Việt, viết hoa chữ cái đầu, kết thúc bằng 'đồng'."""
    if n == 0:
        return "Không đồng"
    neg = n < 0
    n = abs(n)
    # tách theo tỷ để đọc số rất lớn: "một nghìn tỷ"
    def read_below_ty(x: int, leading: bool) -> str:
        groups = []
        while x:
            groups.append(x % 1000)
            x //= 1000
        parts = []
        for i in range(len(groups) - 1, -1, -1):
            g = groups[i]
            if g == 0:
                continue
            is_first = leading and i == len(groups) - 1
            parts.append(_read3(g, not is_first) + UNITS[i])
        return " ".join(parts)

    ty, rest = divmod(n, 1_000_000_000)
    words = []
    if ty:
        words.append(doc_so(ty).removesuffix(" đồng").lower() + " tỷ")
    if rest:
        words.append(read_below_ty(rest, leading=not ty))
    text = " ".join(words).strip()
    text = ("âm " if neg else "") + text + " đồng"
    return text[0].upper() + text[1:]


def build_table(items, ck_pct=None, ck_tien=None, vat="10"):
    lines = ["| STT | Mã | Hạng mục | Đơn vị | Số lượng | Đơn giá (VNĐ) | Thành tiền (VNĐ) |",
             "|---|---|---|---|---|---|---|"]
    cong = 0
    for i, it in enumerate(items, 1):
        sl = float(str(it["so_luong"]).replace(",", "."))
        dg = parse_money(it["don_gia"])
        tt = round(sl * dg)
        cong += tt
        sl_txt = str(int(sl)) if sl.is_integer() else str(sl).replace(".", ",")
        lines.append(f"| {i} | {it.get('ma', '').strip()} | {it['hang_muc'].strip()} | {it['don_vi'].strip()} | "
                     f"{sl_txt} | {fmt(dg)} | {fmt(tt)} |")
    lines.append(f"| | | **Cộng** | | | | **{fmt(cong)}** |")
    base = cong
    if ck_pct:
        ck = round(cong * ck_pct / 100)
        pct = f"{ck_pct:g}".replace(".", ",")
        lines.append(f"| | | **Chiết khấu {pct}%** | | | | **-{fmt(ck)}** |")
        base = cong - ck
        lines.append(f"| | | **Cộng sau chiết khấu** | | | | **{fmt(base)}** |")
    elif ck_tien:
        lines.append(f"| | | **Chiết khấu** | | | | **-{fmt(ck_tien)}** |")
        base = cong - ck_tien
        lines.append(f"| | | **Cộng sau chiết khấu** | | | | **{fmt(base)}** |")
    if str(vat).lower() in ("kct", "khong", "không"):
        lines.append("| | | **Thuế GTGT (không chịu thuế)** | | | | **0** |")
        total = base
    else:
        rate = float(str(vat).replace(",", "."))
        thue = round(base * rate / 100)
        lines.append(f"| | | **Thuế GTGT {rate:g}%** | | | | **{fmt(thue)}** |")
        total = base + thue
    lines.append(f"| | | **Tổng cộng** | | | | **{fmt(total)}** |")
    lines.append("")
    lines.append(f"**Bằng chữ:** {doc_so(total)}.")
    return "\n".join(lines), {"cong": cong, "sau_ck": base, "tong": total}


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", nargs="?", help="File CSV hạng mục")
    ap.add_argument("--chiet-khau", type=float, help="Chiết khấu theo %% trên tổng cộng")
    ap.add_argument("--chiet-khau-tien", help="Chiết khấu bằng số tiền cố định")
    ap.add_argument("--vat", default="10", help="Thuế suất GTGT %% (10, 8, 5, 0) hoặc 'kct' nếu không chịu thuế")
    ap.add_argument("-o", "--output", help="Ghi bảng markdown ra file")
    ap.add_argument("--doc-so", help="Chỉ đọc một số thành chữ")
    args = ap.parse_args()
    if args.doc_so:
        print(doc_so(parse_money(args.doc_so)))
        return
    if not args.csv:
        ap.error("cần file CSV hoặc --doc-so")
    with open(args.csv, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]
    need = {"hang_muc", "don_vi", "so_luong", "don_gia"}
    if not rows or not need <= set(rows[0].keys()):
        print(f"LỖI: CSV cần các cột {', '.join(sorted(need))} (và tuỳ chọn ma, ghi_chu)")
        sys.exit(1)
    try:
        ck_tien = parse_money(args.chiet_khau_tien) if args.chiet_khau_tien else None
        table, tot = build_table(rows, args.chiet_khau, ck_tien, args.vat)
    except (ValueError, KeyError) as e:
        print("LỖI dữ liệu:", e)
        sys.exit(1)
    if args.output:
        Path(args.output).write_text(table + "\n", encoding="utf-8")
        print(f"Đã ghi bảng chi phí: {args.output}")
    print(table)
    print(f"\nTóm tắt: Cộng {fmt(tot['cong'])} | Sau chiết khấu {fmt(tot['sau_ck'])} | Tổng cộng {fmt(tot['tong'])} VNĐ")


if __name__ == "__main__":
    main()
