#!/usr/bin/env python3
"""Khôi phục giá trị thật vào kết quả AI trả về, dựa trên bảng đối chiếu do redact.py tạo.

Chạy trên máy. Chấp nhận các biến thể AI hay viết lại: [SDT_001], [ SDT_001 ], SDT_001, [sdt_001].

Cách dùng:
    python restore.py ket_qua_ai.txt --map tai_lieu_bang_doi_chieu.json [-o ket_qua_that.txt]
"""
import argparse
import json
import re
import sys
from pathlib import Path


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--map", required=True)
    ap.add_argument("-o", "--output")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    entries = json.loads(Path(args.map).read_text(encoding="utf-8"))["entries"]
    lookup = {tok.strip("[]").upper(): info["value"] for tok, info in entries.items()}
    text = Path(args.input).read_text(encoding="utf-8-sig")

    used, unknown = set(), set()

    def repl(m):
        key = m.group(1).upper()
        if key in lookup:
            used.add(key)
            return lookup[key]
        unknown.add(key)
        return m.group(0)

    out = re.sub(r"(?:\[\s*)?\b([A-Za-z]{2,10}_\d{3})\b(?:\s*\])?", repl, text)
    if args.output:
        Path(args.output).write_text(out, encoding="utf-8")
        print(f"Đã khôi phục {len(used)} mã -> {args.output}")
    else:
        print(out)
        print(f"\n(Đã khôi phục {len(used)} mã)", file=sys.stderr)
    if unknown:
        print("CẢNH BÁO: có mã không tìm thấy trong bảng đối chiếu (AI có thể đã tự tạo mã mới): "
              + ", ".join(sorted(unknown)), file=sys.stderr)
    print("Lưu ý: file kết quả đã chứa dữ liệu thật, xử lý như tài liệu nội bộ.", file=sys.stderr)


if __name__ == "__main__":
    main()
