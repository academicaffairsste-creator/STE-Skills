#!/usr/bin/env python3
"""Kiểm tra file prompt trong prompts/ theo khuôn chuẩn của repo.

Khuôn bắt buộc:
- Dòng đầu "# Tiêu đề"
- Các mục: "## Prompt này giải quyết gì", "## Giải quyết như thế nào" (có gạch đầu dòng),
  "## Cách dùng", "## Prompt"
- Một khối ```text ... ``` chứa đủ 5 phần: "## 1. MỤC TIÊU VÀ VAI TRÒ", "## 2. INPUT", "## 3. NHIỆM VỤ",
  "## 4. YÊU CẦU / QUY TẮC", "## 5. OUTPUTS"
- Phần INPUT có chỗ điền dạng [...] (prompt tổng quát) và có ví dụ TỐT / CHƯA TỐT
- NHIỆM VỤ có Task 1..; YÊU CẦU có "Được làm", "Không được làm", "Hỏi lại khi cần"; OUTPUTS có "Tự kiểm tra"
- Không nhắc tới XMind / sơ đồ nguồn, không còn {chỗ_điền} kiểu mẫu skill

Cách dùng:
    python tools/check_prompt.py prompts/              # kiểm tra mọi prompt
    python tools/check_prompt.py prompts/quan-ly/01-*.md
"""
import argparse
import re
import sys
from pathlib import Path

OUTER = ["## Prompt này giải quyết gì", "## Giải quyết như thế nào", "## Cách dùng", "## Prompt"]
INNER = ["## 1. MỤC TIÊU VÀ VAI TRÒ", "## 2. INPUT", "## 3. NHIỆM VỤ", "## 4. YÊU CẦU / QUY TẮC", "## 5. OUTPUTS"]


def check(path: Path):
    errs = []
    s = path.read_text(encoding="utf-8")
    if not s.startswith("# "):
        errs.append("Dòng đầu phải là '# Tiêu đề'")
    pos = -1
    for h in OUTER:
        i = s.find("\n" + h + "\n")
        if i < 0:
            errs.append(f"Thiếu mục '{h}'")
        elif i < pos:
            errs.append(f"Mục '{h}' sai thứ tự")
        pos = max(pos, i)
    how = re.search(r"## Giải quyết như thế nào\n(.*?)\n## ", s, re.S)
    if how and len(re.findall(r"^- ", how.group(1), re.M)) < 3:
        errs.append("'Giải quyết như thế nào' cần ít nhất 3 gạch đầu dòng")
    m = re.search(r"```text\n(.*?)\n```", s, re.S)
    if not m:
        errs.append("Thiếu khối ```text chứa prompt")
        return errs
    body = m.group(1)
    p = -1
    for h in INNER:
        i = body.find(h)
        if i < 0:
            errs.append(f"Prompt thiếu phần '{h}'")
        elif i < p:
            errs.append(f"Phần '{h}' sai thứ tự")
        p = max(p, i)
    inp = re.search(r"## 2\. INPUT(.*?)## 3\.", body, re.S)
    if inp:
        if len(re.findall(r"\[[^\]\n]{2,}\]", inp.group(1))) < 3:
            errs.append("INPUT cần ít nhất 3 chỗ điền dạng [...] để dùng cho nhiều trường hợp")
        if "TỐT" not in inp.group(1) or "CHƯA TỐT" not in inp.group(1):
            errs.append("INPUT thiếu ví dụ TỐT / CHƯA TỐT (few-shot)")
    if not re.search(r"Task 1", body):
        errs.append("NHIỆM VỤ thiếu 'Task 1'")
    for k in ("Được làm", "Không được làm", "Hỏi lại khi cần", "Tự kiểm tra"):
        if k not in body:
            errs.append(f"Prompt thiếu '{k}'")
    if re.search(r"xmind|sơ đồ tư duy|nhánh xmind", s, re.I):
        errs.append("Không được nhắc XMind / sơ đồ nguồn")
    if re.search(r"\{[a-z_]+\}", s):
        errs.append("Còn chỗ trống kiểu {chỗ_điền}; prompt dùng [ ... ]")
    if re.search(r"github\.com|skills\.sh", s, re.I):
        errs.append("Không nhắc nguồn bên ngoài")
    return errs


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    args = ap.parse_args()
    files = []
    for a in args.paths:
        p = Path(a)
        files += sorted(f for f in p.rglob("*.md") if f.name != "README.md") if p.is_dir() else [p]
    bad = 0
    for f in files:
        errs = check(f)
        if errs:
            bad += 1
            print(f"CHƯA ĐẠT {f}")
            for e in errs:
                print("   -", e)
    print(f"\nĐã kiểm tra {len(files)} prompt: {len(files) - bad} ĐẠT, {bad} CHƯA ĐẠT")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
