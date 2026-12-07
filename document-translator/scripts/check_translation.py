#!/usr/bin/env python3
"""Kiểm tra bản dịch so với bản gốc.

Kiểm tra:
1. Số đoạn và số tiêu đề điều khoản của hai bản (lệch nhiều = có thể bị lược / gộp).
2. Con số: mọi con số trong bản gốc (số tiền, phần trăm, số điều, năm...) phải có trong bản dịch.
   So theo chuỗi chữ số đã bỏ dấu phân cách, nên "50,000.50" và "50.000,50" được coi là khớp.
   Ngày dạng chữ tiếng Anh (December 31, 2026) được quy đổi để so với 31/12/2026.
3. Đoạn còn sót tiếng Anh chưa dịch (nhiều từ tiếng Anh nằm ngoài ngoặc đơn).
4. Đoạn dịch quá ngắn so với đoạn gốc tương ứng (khi số đoạn hai bản bằng nhau).
5. (Tuỳ chọn) Bảng thuật ngữ CSV: thuật ngữ gốc có trong bản gốc thì bản dịch phải dùng đúng bản dịch đã chốt.

Cách dùng:
    python check_translation.py source.md ban_dich.md [--glossary glossary.csv]
Thoát với mã 0 nếu không có LỖI (vẫn có thể có CẢNH BÁO), 1 nếu có LỖI.
"""
import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"], 1)}
NUM_RE = re.compile(r"\d[\d.,]*\d|\d")
EN_DATE_RE = re.compile(r"\b(" + "|".join(MONTHS) + r")\s+(\d{1,2}),?\s+(\d{4})", re.I)
EN_DATE2_RE = re.compile(r"\b(\d{1,2})\s+(" + "|".join(MONTHS) + r"),?\s+(\d{4})", re.I)
HEADING_RE = re.compile(r"^\s*((ARTICLE|Article|SECTION|Section|CLAUSE|Clause|ĐIỀU|Điều|MỤC|Mục)\s+[\dIVXLC]+|\d{1,2}(\.\d{1,2}){0,2}\.?\s)")
EN_WORD_RE = re.compile(r"\b[A-Za-z]{2,}\b")
# Hư từ tiếng Anh gần như không trùng với tiếng Việt không dấu: dùng để phát hiện đoạn chưa dịch
EN_FUNCTION = {"the", "shall", "of", "with", "which", "that", "this", "such", "from", "under", "any", "been", "have",
               "has", "will", "would", "must", "for", "by", "or", "not", "are", "is", "be", "its", "their", "upon",
               "within", "after", "before", "between", "and", "hereby", "herein", "thereof", "whether", "unless",
               "at", "per", "on", "was", "were", "these", "those", "into", "than", "should", "could"}
COMMON_KEEP = {"usd", "vnd", "eur", "sow", "nda", "llc", "ltd", "pte", "inc", "co", "jsc", "vat", "pdf", "email", "website", "online"}


def paragraphs(text: str):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def normalize_dates(text: str) -> str:
    text = EN_DATE_RE.sub(lambda m: f"{int(m.group(2)):02d}/{MONTHS[m.group(1).lower()]:02d}/{m.group(3)}", text)
    return EN_DATE2_RE.sub(lambda m: f"{int(m.group(1)):02d}/{MONTHS[m.group(2).lower()]:02d}/{m.group(3)}", text)


def number_keys(text: str) -> Counter:
    keys = Counter()
    for tok in NUM_RE.findall(normalize_dates(text)):
        digits = re.sub(r"\D", "", tok)
        if len(digits) >= 2 or tok.isdigit():
            keys[digits.lstrip("0") or "0"] += 1
    return keys


def english_leftover(p: str, allowed: set) -> int:
    outside = re.sub(r"\([^)]*\)", " ", p)
    outside = re.sub(r"\"[^\"]*\"|“[^”]*”", " ", outside)
    # Chỉ đếm hư từ tiếng Anh (tên riêng, thuật ngữ gốc trong ngoặc, từ tiếng Việt không dấu không bị tính)
    hits = [w.lower() for w in EN_WORD_RE.findall(outside) if w.lower() in EN_FUNCTION]
    return len(hits) if len(hits) >= 2 else 0


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("target")
    ap.add_argument("--glossary")
    ap.add_argument("--ratio", type=float, default=0.5, help="Ngưỡng tỉ lệ độ dài bản dịch/bản gốc tối thiểu (mặc định 0.5)")
    args = ap.parse_args()

    src = Path(args.source).read_text(encoding="utf-8-sig")
    tgt = Path(args.target).read_text(encoding="utf-8-sig")
    sp, tp = paragraphs(src), paragraphs(tgt)
    errors, warnings = [], []

    # 1. Cấu trúc
    sh = sum(1 for p in sp if HEADING_RE.match(p))
    th = sum(1 for p in tp if HEADING_RE.match(p))
    if sh != th:
        errors.append(f"Số tiêu đề điều khoản khác nhau: gốc {sh}, dịch {th}.")
    if abs(len(sp) - len(tp)) > max(2, len(sp) // 20):
        errors.append(f"Số đoạn lệch nhiều: gốc {len(sp)}, dịch {len(tp)} - kiểm tra đoạn bị lược hoặc gộp.")
    elif len(sp) != len(tp):
        warnings.append(f"Số đoạn hơi lệch: gốc {len(sp)}, dịch {len(tp)}.")

    # 2. Con số
    sk, tk = number_keys(src), number_keys(tgt)
    missing = {k: c - tk.get(k, 0) for k, c in sk.items() if c > tk.get(k, 0)}
    if missing:
        sample = ", ".join(f"{k} (thiếu {v})" for k, v in list(missing.items())[:15])
        errors.append(f"{len(missing)} con số có ở bản gốc nhưng thiếu ở bản dịch: {sample}")
    extra = [k for k, c in tk.items() if c > sk.get(k, 0) and len(k) >= 3]
    if extra:
        warnings.append("Con số xuất hiện ở bản dịch nhưng không có/ít hơn ở bản gốc: " + ", ".join(extra[:15]))

    # 5. Thuật ngữ (đọc trước để bỏ qua từ gốc được phép giữ trong ngoặc)
    allowed = set(COMMON_KEEP)
    if args.glossary:
        with open(args.glossary, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            term = (r.get("thuat_ngu_goc") or "").strip()
            vi = (r.get("ban_dich") or "").strip()
            if not term or not vi:
                continue
            allowed.update(w.lower() for w in EN_WORD_RE.findall(term))
            n_src = len(re.findall(rf"\b{re.escape(term)}\b", src, re.I))
            if n_src == 0:
                continue
            alts = [a.strip() for a in vi.split("/") if a.strip()]  # "nghiệm thu / chấp nhận" = 2 phương án
            n_vi = sum(len(re.findall(re.escape(a), tgt, re.I)) for a in alts)
            if n_vi == 0:
                errors.append(f"Thuật ngữ '{term}' xuất hiện {n_src} lần ở bản gốc nhưng bản dịch không dùng '{vi}'.")
            elif n_vi < n_src * 0.5:
                warnings.append(f"Thuật ngữ '{term}': gốc {n_src} lần, '{vi}' chỉ {n_vi} lần - có thể dịch không nhất quán.")

    # 3. Tiếng Anh còn sót
    for i, p in enumerate(tp, 1):
        n = english_leftover(p, allowed)
        if n:
            warnings.append(f"Đoạn dịch {i}: còn {n} hư từ tiếng Anh ngoài ngoặc - kiểm tra đoạn chưa dịch: \"{p[:70]}...\"")

    # 4. Đoạn quá ngắn
    if len(sp) == len(tp):
        for i, (a, b) in enumerate(zip(sp, tp), 1):
            if len(a) > 80 and len(b) < len(a) * args.ratio:
                warnings.append(f"Đoạn {i}: bản dịch ngắn bất thường ({len(b)}/{len(a)} ký tự) - có thể bị lược.")

    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Gốc: {len(sp)} đoạn, {sh} tiêu đề | Dịch: {len(tp)} đoạn, {th} tiêu đề")
    for w in warnings:
        print("CẢNH BÁO:", w)
    for e in errors:
        print("LỖI:", e)
    if errors:
        print(f"\nKết quả: CHƯA ĐẠT ({len(errors)} lỗi, {len(warnings)} cảnh báo)")
        sys.exit(1)
    print(f"\nKết quả: ĐẠT ({len(warnings)} cảnh báo cần xem)")


if __name__ == "__main__":
    main()
