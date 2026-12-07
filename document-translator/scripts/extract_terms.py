#!/usr/bin/env python3
"""Rút danh sách thuật ngữ ứng viên từ tài liệu gốc tiếng Anh để lập bảng thuật ngữ trước khi dịch.

Nguồn ứng viên:
1. Thuật ngữ được định nghĩa: "X" means ..., (the "X"), (hereinafter "X"), "X" shall mean ...
2. Cụm từ viết hoa lặp lại từ 2 lần (Confidential Information, Purchase Order...)
3. Thuật ngữ pháp lý - thương mại thường gặp có trong từ điển dựng sẵn (indemnify, force majeure...)

Kết quả: file CSV theo mẫu assets/glossary-template.csv, cột ban_dich được điền gợi ý nếu có trong từ điển,
cột ghi_chu cho biết nguồn ứng viên, cột xuat_hien_lan_dau là đoạn đầu tiên chứa thuật ngữ.
Người dịch (Claude) phải rà lại, chốt bản dịch, xoá dòng không cần.

Cách dùng:
    python extract_terms.py work/source.md -o work/glossary.csv [--merge glossary_cong_ty.csv]
"""
import argparse
import csv
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

DICT = OrderedDict([
    ("agreement", "Hợp đồng"), ("party", "Bên"), ("parties", "Các Bên"), ("effective date", "Ngày Hiệu lực"),
    ("term", "Thời hạn"), ("termination", "Chấm dứt"), ("terminate", "chấm dứt"), ("for convenience", "không cần lý do"),
    ("material breach", "vi phạm nghiêm trọng"), ("breach", "vi phạm"), ("cure period", "thời hạn khắc phục"),
    ("indemnify", "bồi hoàn"), ("indemnification", "bồi hoàn thiệt hại"), ("hold harmless", "bảo đảm không gây thiệt hại"),
    ("limitation of liability", "giới hạn trách nhiệm"), ("consequential damages", "thiệt hại hệ quả"),
    ("indirect damages", "thiệt hại gián tiếp"), ("liquidated damages", "khoản bồi thường ấn định trước"),
    ("penalty", "phạt vi phạm"), ("warranty", "bảo đảm"), ("warranties", "các bảo đảm"),
    ("representations and warranties", "tuyên bố và bảo đảm"), ("force majeure", "sự kiện bất khả kháng"),
    ("confidential information", "Thông tin Bảo mật"), ("intellectual property rights", "Quyền Sở hữu Trí tuệ"),
    ("intellectual property", "sở hữu trí tuệ"), ("assignment", "chuyển nhượng"), ("assign", "chuyển nhượng"),
    ("governing law", "luật điều chỉnh"), ("jurisdiction", "thẩm quyền giải quyết"), ("arbitration", "trọng tài"),
    ("exclusivity", "độc quyền"), ("non-compete", "không cạnh tranh"), ("non-solicitation", "không lôi kéo"),
    ("automatically renew", "tự động gia hạn"), ("invoice", "hóa đơn"), ("purchase order", "đơn đặt hàng"),
    ("deliverables", "sản phẩm bàn giao"), ("acceptance", "nghiệm thu / chấp nhận"), ("statement of work", "bản mô tả công việc"),
    ("exhibit", "Phụ lục"), ("schedule", "Phụ lục"), ("appendix", "Phụ lục"), ("annex", "Phụ lục"),
    ("consideration", "khoản đối ứng"), ("waiver", "từ bỏ quyền"), ("severability", "tính độc lập của các điều khoản"),
    ("entire agreement", "toàn bộ thỏa thuận"), ("counterparts", "các bản đối ứng"), ("notice", "thông báo"),
    ("business day", "Ngày Làm việc"), ("telegraphic transfer", "chuyển tiền điện"), ("letter of credit", "thư tín dụng (L/C)"),
    ("subcontractor", "nhà thầu phụ"), ("affiliate", "công ty liên kết"), ("best efforts", "nỗ lực cao nhất"),
    ("reasonable efforts", "nỗ lực hợp lý"), ("sole discretion", "toàn quyền quyết định"), ("including without limitation", "bao gồm nhưng không giới hạn ở"),
    ("notwithstanding", "bất kể"), ("subject to", "tuỳ thuộc vào"), ("audit", "kiểm toán / kiểm tra"),
    ("specifications", "quy cách kỹ thuật"), ("defective", "bị lỗi"), ("incoterms", "Incoterms"),
])
DEF_PATTERNS = [
    re.compile(r"[\"“]([A-Z][\w\- ]{1,60}?)[\"”]\s+(?:shall\s+)?means?\b"),
    re.compile(r"\((?:the\s+|hereinafter\s+(?:referred\s+to\s+as\s+)?(?:the\s+)?)?[\"“]([A-Z][\w\- ]{1,60}?)[\"”]\)"),
    re.compile(r"(?:hereinafter|referred to as)\s+(?:the\s+)?[\"“]([A-Z][\w\- ]{1,60}?)[\"”]"),
]
CAP_PHRASE = re.compile(r"\b([A-Z][a-z]+(?:\s+(?:of|and|for|to|the)?\s*[A-Z][a-z]+){1,4})\b")
STOP_START = {"This", "The", "Any", "Each", "In", "If", "All", "No", "Such", "Article", "Section", "Clause", "Exhibit", "Schedule"}


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("-o", "--output", default="glossary.csv")
    ap.add_argument("--merge", help="Bảng thuật ngữ có sẵn của công ty (CSV cùng cột) - ưu tiên cao nhất")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    text = Path(args.source).read_text(encoding="utf-8-sig")
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]

    def first_para(term):
        for p in paras:
            if re.search(rf"\b{re.escape(term)}\b", p, re.I):
                m = re.match(r"^\s*((?:Article|Section|Clause|Exhibit|Schedule)\s+[\w.]+|\d+(?:\.\d+)*)", p)
                return m.group(1) if m else p[:30] + "..."
        return ""

    rows = OrderedDict()  # key lower -> dict

    def add(term, note, vi=""):
        key = term.lower()
        if key in rows:
            if note not in rows[key]["ghi_chu"]:
                rows[key]["ghi_chu"] += "; " + note
            return
        rows[key] = {"thuat_ngu_goc": term, "ban_dich": vi or DICT.get(key, ""), "ghi_chu": note,
                     "xuat_hien_lan_dau": first_para(term)}

    if args.merge:
        with open(args.merge, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("thuat_ngu_goc"):
                    add(r["thuat_ngu_goc"].strip(), "Bảng thuật ngữ công ty (ưu tiên)", (r.get("ban_dich") or "").strip())

    for rx in DEF_PATTERNS:
        for m in rx.finditer(text):
            add(m.group(1).strip(), "Thuật ngữ được định nghĩa - viết hoa nhất quán")

    counts = Counter(m.group(1) for m in CAP_PHRASE.finditer(text) if m.group(1).split()[0] not in STOP_START)
    for phrase, n in counts.most_common():
        if n >= 2:
            add(phrase, f"Cụm viết hoa lặp {n} lần")

    low = text.lower()
    for term, vi in DICT.items():
        n = len(re.findall(rf"\b{re.escape(term)}\b", low))
        if n:
            add(term, f"Thuật ngữ pháp lý - thương mại ({n} lần)", vi)

    with open(args.output, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["thuat_ngu_goc", "ban_dich", "ghi_chu", "xuat_hien_lan_dau"])
        w.writeheader()
        w.writerows(rows.values())
    empty = sum(1 for r in rows.values() if not r["ban_dich"])
    print(f"Đã ghi {len(rows)} thuật ngữ ứng viên -> {args.output}")
    print(f"- Có gợi ý bản dịch: {len(rows) - empty} | Cần tự chốt bản dịch: {empty}")
    print("Rà lại toàn bộ: chốt bản dịch, xoá dòng không phải thuật ngữ, thêm thuật ngữ còn thiếu.")


if __name__ == "__main__":
    main()
