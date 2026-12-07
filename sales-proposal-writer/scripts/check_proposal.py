#!/usr/bin/env python3
"""Kiểm tra bản đề xuất (proposal) markdown theo mẫu assets/proposal-template.md trước khi gửi khách.

Kiểm tra:
 1. Đủ 5 phần cố định (Vấn đề của khách hàng, Giải pháp, Lộ trình triển khai, Chi phí, Vì sao chọn chúng tôi)
    và các phần kèm theo (Tóm tắt điều hành, Điều khoản và giả định, Bước tiếp theo, Hiệu lực báo giá).
 2. Không còn chỗ trống {…}; không còn đánh dấu [[cần xác nhận ...]] (trừ khi --nhap).
 3. Mỗi vấn đề V1, V2... ở phần 1 đều có giải pháp trong bảng đối chiếu ở phần 2 (và ngược lại).
 4. Bảng chi phí: thành tiền = số lượng x đơn giá; Cộng; Chiết khấu; Cộng sau chiết khấu; Thuế GTGT; Tổng cộng
    đều tính đúng; "Bằng chữ" khớp Tổng cộng; bảng tiến độ thanh toán (nếu có) cộng đúng Tổng cộng và 100%.
 5. Lộ trình: mỗi dòng có ngày dd/mm/yyyy hợp lệ, kết thúc không trước bắt đầu, không trước ngày đề xuất.
 6. Hiệu lực báo giá có ngày cụ thể, sau ngày đề xuất.
 7. Cảnh báo câu hứa hẹn tuyệt đối ("cam kết 100%", "đảm bảo tuyệt đối", "số 1"...).
 8. (--config) Mã hạng mục có trong bảng giá của công ty; đơn giá thấp hơn giá niêm yết; chiết khấu vượt mức tối đa.

Cách dùng:
    python check_proposal.py de_xuat.md [--config cau-hinh-cong-ty.md] [--nhap]
Thoát với mã 0 nếu đạt, 1 nếu có lỗi.
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pricing import doc_so, fmt, parse_money  # noqa: E402

REQUIRED = [
    ("Tóm tắt điều hành", r"tóm tắt điều hành"),
    ("1. Vấn đề của khách hàng", r"vấn đề của khách"),
    ("2. Giải pháp", r"giải pháp"),
    ("3. Lộ trình triển khai", r"lộ trình"),
    ("4. Chi phí", r"chi phí"),
    ("5. Vì sao chọn chúng tôi", r"vì sao chọn"),
    ("Điều khoản và giả định", r"điều khoản"),
    ("Bước tiếp theo", r"bước tiếp theo"),
    ("Hiệu lực báo giá", r"hiệu lực"),
]
DATE_RE = re.compile(r"\b(\d{2}/\d{2}/\d{4})\b")
OVERPROMISE = [r"cam kết 100", r"đảm bảo tuyệt đối", r"bảo đảm tuyệt đối", r"chắc chắn (tăng|giảm|đạt)",
               r"\bsố 1\b", r"số một thị trường", r"duy nhất tại việt nam", r"tốt nhất thị trường",
               r"không bao giờ (lỗi|sai)", r"100% không"]


def headings(text):
    return [(m.start(), m.group(1), m.group(2)) for m in re.finditer(r"^(#{1,3})\s+(.+)$", text, re.M)]


def section(text, pattern, level=2):
    """Nội dung từ heading cấp `level` khớp pattern đến heading cùng cấp hoặc cao hơn tiếp theo."""
    hs = headings(text)
    for i, (pos, hashes, title) in enumerate(hs):
        if len(hashes) == level and re.search(pattern, title, re.I):
            end = len(text)
            for pos2, h2, _ in hs[i + 1:]:
                if len(h2) <= level:
                    end = pos2
                    break
            return text[pos:end]
    return ""


def tables(block):
    out, cur = [], []
    for line in block.splitlines():
        if line.strip().startswith("|"):
            cur.append(line.strip())
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    res = []
    for t in out:
        if len(t) < 2:
            continue
        head = [c.strip() for c in t[0].strip("|").split("|")]
        rows = [[c.strip() for c in r.strip("|").split("|")] for r in t[2:]]
        res.append((head, rows))
    return res


def col(head, *names):
    for i, h in enumerate(head):
        hl = h.lower()
        if any(n in hl for n in names):
            return i
    return None


def clean(s):
    return s.replace("**", "").strip()


def parse_date(s):
    return datetime.strptime(s, "%d/%m/%Y")


def check_costs(sec, E, W):
    found = None
    for head, rows in tables(sec):
        if col(head, "thành tiền") is not None and col(head, "đơn giá") is not None:
            found = (head, rows)
            break
    if not found:
        E.append("Mục Chi phí không có bảng chi phí (cần cột Số lượng, Đơn giá, Thành tiền)")
        return None
    head, rows = found
    i_sl, i_dg, i_tt = col(head, "số lượng", "sl"), col(head, "đơn giá"), col(head, "thành tiền")
    i_name, i_ma = col(head, "hạng mục", "nội dung"), col(head, "mã")
    items, summary = [], {}
    for r in rows:
        if len(r) <= max(i_tt, i_dg, i_sl or 0):
            E.append(f"Bảng chi phí: dòng thiếu ô: {' | '.join(r)}")
            continue
        label = clean(r[i_name]) if i_name is not None else ""
        if r[0].strip().isdigit():
            try:
                sl = float(clean(r[i_sl]).replace(".", "").replace(",", ".")) if i_sl is not None else 1
                dg, tt = parse_money(clean(r[i_dg])), parse_money(clean(r[i_tt]))
            except ValueError:
                E.append(f"Bảng chi phí: không đọc được số ở dòng '{label}'")
                continue
            if round(sl * dg) != tt:
                E.append(f"Dòng '{label}': {clean(r[i_sl])} x {fmt(dg)} = {fmt(round(sl * dg))}, bảng ghi {fmt(tt)}")
            items.append({"ma": clean(r[i_ma]) if i_ma is not None else "", "ten": label, "dg": dg, "tt": tt})
        else:
            key = label.lower()
            try:
                val = parse_money(clean(r[i_tt]))
            except ValueError:
                continue
            if key.startswith("cộng sau"):
                summary["sau_ck"] = val
            elif key.startswith("cộng"):
                summary["cong"] = val
            elif key.startswith("chiết khấu"):
                summary["ck"] = abs(val)
                m = re.search(r"([\d.,]+)\s*%", label)
                summary["ck_pct"] = float(m.group(1).replace(",", ".")) if m else None
            elif key.startswith("thuế"):
                summary["vat"] = val
                m = re.search(r"([\d.,]+)\s*%", label)
                summary["vat_pct"] = float(m.group(1).replace(",", ".")) if m else None
                summary["kct"] = "không chịu" in key
            elif key.startswith("tổng"):
                summary["tong"] = val
    if not items:
        E.append("Bảng chi phí không có dòng hạng mục nào (cột STT phải là số)")
        return None
    cong = sum(i["tt"] for i in items)
    if "cong" not in summary:
        E.append("Bảng chi phí thiếu dòng 'Cộng'")
    elif summary["cong"] != cong:
        E.append(f"Dòng Cộng ghi {fmt(summary['cong'])}, tính lại {fmt(cong)}")
    base = cong
    if "ck" in summary:
        if summary.get("ck_pct") is not None and round(cong * summary["ck_pct"] / 100) != summary["ck"]:
            E.append(f"Chiết khấu {summary['ck_pct']:g}% của {fmt(cong)} là {fmt(round(cong * summary['ck_pct'] / 100))}, bảng ghi {fmt(summary['ck'])}")
        base = cong - summary["ck"]
        if summary.get("sau_ck") is None:
            E.append("Có chiết khấu nhưng thiếu dòng 'Cộng sau chiết khấu'")
        elif summary["sau_ck"] != base:
            E.append(f"Cộng sau chiết khấu ghi {fmt(summary['sau_ck'])}, tính lại {fmt(base)}")
    if "vat" not in summary:
        E.append("Bảng chi phí thiếu dòng Thuế GTGT (ghi rõ thuế suất hoặc 'không chịu thuế')")
        vat = 0
    else:
        if summary.get("kct"):
            vat = 0
        elif summary.get("vat_pct") is None:
            E.append("Dòng Thuế GTGT chưa ghi thuế suất %")
            vat = summary["vat"]
        else:
            vat = round(base * summary["vat_pct"] / 100)
            if vat != summary["vat"]:
                E.append(f"Thuế GTGT {summary['vat_pct']:g}% của {fmt(base)} là {fmt(vat)}, bảng ghi {fmt(summary['vat'])}")
    total = base + vat
    if "tong" not in summary:
        E.append("Bảng chi phí thiếu dòng 'Tổng cộng'")
    elif summary["tong"] != total:
        E.append(f"Tổng cộng ghi {fmt(summary['tong'])}, tính lại {fmt(total)}")
    m = re.search(r"Bằng chữ:?\**:?\s*(.+)", sec)
    if not m:
        E.append("Thiếu dòng 'Bằng chữ' dưới bảng chi phí")
    else:
        got = m.group(1).strip().rstrip(".").strip("*").strip().lower()
        if got != doc_so(total).lower():
            E.append(f"Bằng chữ chưa khớp. Đúng phải là: '{doc_so(total)}'")
    # tiến độ thanh toán (nếu có): tổng các đợt = Tổng cộng, tổng tỷ lệ = 100%
    for head, rows in tables(sec):
        i_tl, i_st = col(head, "tỷ lệ"), col(head, "số tiền")
        if i_tl is None or i_st is None:
            continue
        try:
            amounts = [parse_money(clean(r[i_st])) for r in rows if len(r) > i_st and clean(r[i_st])]
            pcts = [float(clean(r[i_tl]).rstrip("%").replace(",", ".")) for r in rows if len(r) > i_tl and clean(r[i_tl])]
        except ValueError:
            W.append("Không đọc được bảng tiến độ thanh toán")
            continue
        if amounts and sum(amounts) != total:
            E.append(f"Tổng các đợt thanh toán {fmt(sum(amounts))} khác Tổng cộng {fmt(total)}")
        if pcts and abs(sum(pcts) - 100) > 1e-6:
            E.append(f"Tổng tỷ lệ các đợt thanh toán là {sum(pcts):g}%, phải bằng 100%")
    return {"items": items, "ck_pct": summary.get("ck_pct"), "ck": summary.get("ck", 0), "cong": cong}


def load_config(path):
    text = Path(path).read_text(encoding="utf-8")
    prices, max_ck = {}, None
    sec = section(text, r"bảng giá") or text
    for head, rows in tables(sec):
        i_ma, i_dg = col(head, "mã"), col(head, "đơn giá")
        if i_ma is None or i_dg is None:
            continue
        for r in rows:
            if len(r) > max(i_ma, i_dg) and clean(r[i_ma]):
                try:
                    prices[clean(r[i_ma])] = parse_money(clean(r[i_dg]))
                except ValueError:
                    prices[clean(r[i_ma])] = None
    m = re.search(r"chiết khấu tối đa[^\d\n]*([\d.,]+)\s*%", text, re.I)
    if m:
        max_ck = float(m.group(1).replace(",", "."))
    return prices, max_ck


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("proposal", help="File proposal .md")
    ap.add_argument("--config", help="File cấu hình công ty (bảng giá, chiết khấu tối đa)")
    ap.add_argument("--nhap", action="store_true", help="Bản nháp: [[cần xác nhận]] chỉ là cảnh báo")
    args = ap.parse_args()
    text = Path(args.proposal).read_text(encoding="utf-8")
    E, W = [], []

    for label, pat in REQUIRED:
        if not section(text, pat):
            E.append(f"Thiếu phần: {label} (tiêu đề cấp ##)")

    left = re.findall(r"\{[^{}\n]{1,80}\}", text)
    if left:
        E.append(f"Còn {len(left)} chỗ trống của mẫu chưa điền, ví dụ: {left[0]}")
    todo = re.findall(r"\[\[[^\]]*\]\]", text)
    if todo:
        (W if args.nhap else E).append(f"Còn {len(todo)} đánh dấu cần xác nhận, ví dụ: {todo[0]} - xử lý trước khi gửi khách")

    # ngày đề xuất
    m = re.search(r"Ngày (?:đề xuất|lập)[^\d\n]*(\d{2}/\d{2}/\d{4})", text)
    prop_date = None
    if not m:
        E.append("Trang bìa thiếu 'Ngày đề xuất: dd/mm/yyyy'")
    else:
        try:
            prop_date = parse_date(m.group(1))
        except ValueError:
            E.append(f"Ngày đề xuất {m.group(1)} không hợp lệ")

    # 3. đối chiếu vấn đề - giải pháp
    s1, s2 = section(text, r"vấn đề của khách"), section(text, r"giải pháp")
    pains = sorted(set(re.findall(r"\bV(\d{1,2})\b", s1)), key=int)
    if not pains:
        E.append("Phần 1 chưa đánh mã vấn đề V1, V2... để đối chiếu với giải pháp")
    mapped = {}
    for head, rows in tables(s2):
        i_v, i_gp = col(head, "vấn đề"), col(head, "giải pháp")
        if i_v is None or i_gp is None:
            continue
        for r in rows:
            if len(r) > max(i_v, i_gp):
                for v in re.findall(r"\bV(\d{1,2})\b", r[i_v]):
                    if clean(r[i_gp]) and clean(r[i_gp]) not in ("-", "Không có"):
                        mapped[v] = True
    if pains and not mapped:
        E.append("Phần 2 thiếu bảng đối chiếu 'Vấn đề | Giải pháp đáp ứng' theo mã V1, V2...")
    for v in pains:
        if v not in mapped:
            E.append(f"Vấn đề V{v} chưa có giải pháp tương ứng trong bảng đối chiếu ở phần 2")
    for v in mapped:
        if v not in pains:
            W.append(f"Bảng đối chiếu có V{v} nhưng phần 1 không nêu vấn đề này")

    # 4. chi phí
    s4 = section(text, r"chi phí")
    cost = check_costs(s4, E, W) if s4 else None

    # 5. lộ trình
    s3 = section(text, r"lộ trình")
    rows_checked = 0
    for head, rows in tables(s3):
        for r in rows:
            dates = DATE_RE.findall(" ".join(r))
            name = clean(r[0]) or clean(r[1]) if len(r) > 1 else clean(r[0])
            if not dates:
                E.append(f"Lộ trình: dòng '{name}' chưa có mốc ngày dd/mm/yyyy")
                continue
            rows_checked += 1
            try:
                ds = [parse_date(d) for d in dates]
            except ValueError:
                E.append(f"Lộ trình: dòng '{name}' có ngày không tồn tại")
                continue
            if len(ds) >= 2 and ds[1] < ds[0]:
                E.append(f"Lộ trình: dòng '{name}' ngày kết thúc trước ngày bắt đầu")
            if prop_date and min(ds) < prop_date:
                E.append(f"Lộ trình: dòng '{name}' có mốc trước ngày đề xuất")
    if s3 and not rows_checked and not any("Lộ trình" in e for e in E):
        E.append("Phần Lộ trình chưa có bảng mốc thời gian")

    # 6. hiệu lực
    s_hl = section(text, r"hiệu lực")
    d_hl = DATE_RE.findall(s_hl)
    if s_hl and not d_hl:
        E.append("Hiệu lực báo giá chưa ghi ngày cụ thể ('đến hết ngày dd/mm/yyyy')")
    elif d_hl and prop_date:
        try:
            hl = parse_date(d_hl[0])
            days = (hl - prop_date).days
            if days <= 0:
                E.append("Ngày hết hiệu lực báo giá phải sau ngày đề xuất")
            elif days > 90:
                W.append(f"Hiệu lực báo giá {days} ngày - dài hơn thông lệ 15-60 ngày, cân nhắc rủi ro giá")
        except ValueError:
            E.append(f"Ngày hiệu lực {d_hl[0]} không hợp lệ")

    # 7. hứa hẹn tuyệt đối
    low = text.lower()
    for pat in OVERPROMISE:
        mm = re.search(pat, low)
        if mm:
            W.append(f"Câu hứa hẹn tuyệt đối/khó chứng minh: '{mm.group(0)}' - chỉ giữ nếu có trong năng lực đã xác nhận")

    # 8. cấu hình công ty
    if args.config and cost:
        prices, max_ck = load_config(args.config)
        if not prices:
            W.append("Không đọc được bảng giá trong file cấu hình (cần bảng có cột Mã và Đơn giá)")
        for it in cost["items"]:
            if not it["ma"]:
                W.append(f"Hạng mục '{it['ten']}' không có mã - không đối chiếu được với bảng giá")
            elif it["ma"] not in prices:
                E.append(f"Hạng mục '{it['ten']}' (mã {it['ma']}) không có trong bảng giá/năng lực của công ty")
            elif prices[it["ma"]] and it["dg"] < prices[it["ma"]]:
                W.append(f"Hạng mục {it['ma']}: đơn giá {fmt(it['dg'])} thấp hơn giá niêm yết {fmt(prices[it['ma']])} - cần người có thẩm quyền duyệt")
        if max_ck is not None and cost["cong"]:
            pct = cost["ck_pct"] if cost["ck_pct"] is not None else cost["ck"] * 100 / cost["cong"]
            if pct > max_ck + 1e-9:
                E.append(f"Chiết khấu {pct:g}% vượt mức tối đa {max_ck:g}% trong cấu hình - cần phê duyệt trước khi gửi")

    for w in W:
        print("CẢNH BÁO:", w)
    if E:
        for e in E:
            print("LỖI:", e)
        print(f"\nKết quả: CHƯA ĐẠT ({len(E)} lỗi)")
        sys.exit(1)
    print("Kết quả: ĐẠT")


if __name__ == "__main__":
    main()
