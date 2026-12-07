#!/usr/bin/env python3
"""Lập lịch thanh toán theo đợt cho hợp đồng và đọc số tiền thành chữ tiếng Việt.

Dùng khi soạn Điều Thanh toán: tính số tiền từng đợt từ tổng giá trị và tỷ lệ %,
ghi kèm "bằng chữ", và cho biết bao nhiêu tiền bên mua phải trả TRƯỚC khi nhận hàng
(rủi ro của bên mua) và bao nhiêu tiền hàng đã giao nhưng chưa thu (rủi ro của bên bán).

Cách dùng:
    # Lịch thanh toán: mỗi --dot có dạng "Tên đợt:tỷ lệ %:truoc|sau"
    #   truoc = trả trước khi nhận hàng/dịch vụ; sau = trả sau khi đã nhận
    python payment_schedule.py --tong 4217400000 \\
        --dot "Tạm ứng sau khi ký:20:truoc" \\
        --dot "Lô 1 - trong 30 ngày sau khi nhận hàng:20:sau" ...
    # Chỉ đọc số thành chữ
    python payment_schedule.py --doc-so 4217400000

Kết quả: bảng Markdown (dán vào hợp đồng) + phần phân tích rủi ro dòng tiền.
Mã thoát 0 = đạt; 1 = tổng tỷ lệ khác 100% hoặc tham số sai.
"""
import argparse
import sys

DIGITS = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]


def _read_3(n, full):
    """Đọc nhóm 3 chữ số. full=True khi phía trước đã có nhóm lớn hơn."""
    h, t, u = n // 100, (n // 10) % 10, n % 10
    words = []
    if h or full:
        words += [DIGITS[h], "trăm"]
    if t == 0:
        if u and (h or full):
            words.append("linh")
        if u:
            words.append(DIGITS[u])
    elif t == 1:
        words.append("mười")
        if u:
            words.append("lăm" if u == 5 else DIGITS[u])
    else:
        words += [DIGITS[t], "mươi"]
        if u == 1:
            words.append("mốt")
        elif u == 5:
            words.append("lăm")
        elif u:
            words.append(DIGITS[u])
    return words


def so_thanh_chu(n: int) -> str:
    """4217400000 -> 'Bốn tỷ hai trăm mười bảy triệu bốn trăm nghìn'."""
    if n == 0:
        return "Không"
    if n < 0:
        return "Âm " + so_thanh_chu(-n).lower()
    words = []
    ty, rest = divmod(n, 10 ** 9)
    if ty:
        words += so_thanh_chu(ty).lower().split() + ["tỷ"]
    full = bool(ty)
    for scale, name in ((10 ** 6, "triệu"), (10 ** 3, "nghìn"), (1, "")):
        g, rest = divmod(rest, scale)
        if g:
            words += _read_3(g, full) + ([name] if name else [])
            full = True
    s = " ".join(words)
    return s[0].upper() + s[1:]


def fmt(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tong", type=int, help="Tổng giá trị hợp đồng (đồng, đã gồm VAT nếu thanh toán gồm VAT)")
    ap.add_argument("--dot", action="append", default=[], help='"Tên đợt:tỷ lệ %%:truoc|sau" (lặp lại cho mỗi đợt)')
    ap.add_argument("--don-vi", default="đồng", help="Đơn vị tiền (mặc định: đồng)")
    ap.add_argument("--doc-so", type=int, help="Chỉ đọc một số tiền thành chữ rồi thoát")
    args = ap.parse_args()

    if args.doc_so is not None:
        print(f"{fmt(args.doc_so)} {args.don_vi} (Bằng chữ: {so_thanh_chu(args.doc_so)} {args.don_vi})")
        return 0
    if not args.tong or not args.dot:
        ap.error("Cần --tong và ít nhất một --dot (hoặc dùng --doc-so).")

    dots = []
    for d in args.dot:
        parts = [p.strip() for p in d.rsplit(":", 2)]
        if len(parts) != 3 or parts[2] not in ("truoc", "sau"):
            print(f'LỖI: --dot "{d}" phải có dạng "Tên:tỷ lệ:truoc|sau"')
            return 1
        try:
            pct = float(parts[1].replace(",", "."))
        except ValueError:
            print(f"LỖI: tỷ lệ '{parts[1]}' không phải số")
            return 1
        dots.append((parts[0], pct, parts[2]))

    total_pct = sum(p for _, p, _ in dots)
    amounts = [round(args.tong * p / 100) for _, p, _ in dots]
    if abs(total_pct - 100) < 1e-9:
        amounts[-1] += args.tong - sum(amounts)  # đợt cuối nhận phần chênh do làm tròn

    print("| Đợt | Nội dung và điều kiện | Tỷ lệ | Số tiền (" + args.don_vi + ") | Bằng chữ |")
    print("|---|---|---|---|---|")
    for i, ((name, pct, _), amt) in enumerate(zip(dots, amounts), 1):
        pct_s = f"{pct:g}".replace(".", ",")
        print(f"| {i} | {name} | {pct_s}% | {fmt(amt)} | {so_thanh_chu(amt)} {args.don_vi} |")
    print(f"| | **Tổng cộng** | **{total_pct:g}%** | **{fmt(sum(amounts))}** | {so_thanh_chu(sum(amounts))} {args.don_vi} |")

    truoc = sum(a for (_, _, k), a in zip(dots, amounts) if k == "truoc")
    sau = sum(a for (_, _, k), a in zip(dots, amounts) if k == "sau")
    print("\n## Phân tích dòng tiền")
    print(f"- Bên mua trả TRƯỚC khi nhận hàng/dịch vụ: {fmt(truoc)} {args.don_vi} ({truoc / args.tong * 100:.1f}%) - rủi ro của bên mua.")
    print(f"- Bên bán giao TRƯỚC rồi mới thu: {fmt(sau)} {args.don_vi} ({sau / args.tong * 100:.1f}%) - rủi ro của bên bán.")
    tips = []
    if truoc / args.tong > 0.3:
        tips.append("Trả trước trên 30%: bên mua nên đòi bảo lãnh hoàn tạm ứng của ngân hàng hoặc chia nhỏ tạm ứng theo lô.")
    elif truoc:
        tips.append("Có khoản trả trước: ghi rõ điều kiện hoàn trả khi bên bán không giao hàng và cách khấu trừ vào các đợt sau.")
    if sau / args.tong > 0.5:
        tips.append("Trên 50% giá trị trả sau: bên bán thường đòi bảo lãnh thanh toán, L/C hoặc hạn mức công nợ; bên mua nên chuẩn bị phương án.")
    for t in tips:
        print("- Gợi ý: " + t)

    if abs(total_pct - 100) >= 1e-9:
        print(f"\nLỖI: Tổng tỷ lệ các đợt là {total_pct:g}%, phải bằng 100%.")
        return 1
    print("\nKết quả: ĐẠT (tổng các đợt khớp tổng giá trị hợp đồng)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
