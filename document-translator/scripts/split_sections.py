#!/usr/bin/env python3
"""Trích văn bản, lập bản đồ cấu trúc và chia tài liệu thành các phần theo điều khoản.

Hỗ trợ: .docx (cần python-docx, đọc cả bảng), .txt, .md.
Kết quả trong thư mục đầu ra:
- source.md        : toàn văn đã trích (mỗi đoạn một dòng, cách nhau dòng trống)
- structure.md     : danh sách tiêu đề điều khoản và số đoạn của mỗi điều
- chunk_XX.md      : các phần để dịch tuần tự, cắt tại ranh giới điều khoản

Cách dùng:
    python split_sections.py <file> -o work/ [--max-paras 30]
"""
import argparse
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(
    r"^\s*("
    r"(ARTICLE|Article|SECTION|Section|CLAUSE|Clause|SCHEDULE|Schedule|EXHIBIT|Exhibit|APPENDIX|Appendix|ANNEX|Annex)\s+[\dIVXLC]+[A-Z]?"
    r"|(ĐIỀU|Điều|MỤC|Mục|CHƯƠNG|Chương|PHỤ LỤC|Phụ lục)\s+[\dIVXLC]+"
    r"|\d{1,2}(\.\d{1,2}){0,2}\.?\s+[A-ZĐÀ-Ỹ]"
    r")"
)


def read_paragraphs(path: Path):
    suffix = path.suffix.lower()
    if suffix == ".docx":
        try:
            import docx  # type: ignore
        except ImportError:
            sys.exit("Cần cài python-docx để đọc .docx: pip install python-docx")
        d = docx.Document(str(path))
        paras = [p.text.strip() for p in d.paragraphs]
        for t_idx, table in enumerate(d.tables, 1):
            paras.append(f"[Bảng {t_idx}]")
            for row in table.rows:
                paras.append(" | ".join(c.text.strip() for c in row.cells))
        return [p for p in paras if p]
    if suffix in (".txt", ".md"):
        text = path.read_text(encoding="utf-8-sig")
        blocks = re.split(r"\n\s*\n", text)
        if len(blocks) < 3:  # file không có dòng trống: mỗi dòng là một đoạn
            blocks = text.splitlines()
        return [b.strip().replace("\n", " ") for b in blocks if b.strip()]
    sys.exit(f"Định dạng {suffix} chưa hỗ trợ. Với PDF, hãy trích văn bản ra .txt trước.")


def is_heading(p: str) -> bool:
    return bool(HEADING_RE.match(p)) and len(p) < 150


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("-o", "--outdir", default="work")
    ap.add_argument("--max-paras", type=int, default=30)
    args = ap.parse_args()

    paras = read_paragraphs(Path(args.input))
    out = Path(args.outdir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "source.md").write_text("\n\n".join(paras) + "\n", encoding="utf-8")

    # Bản đồ cấu trúc
    sections = []  # [heading, start_idx, count]
    for i, p in enumerate(paras):
        if is_heading(p) or not sections:
            sections.append([p if is_heading(p) else "(Phần mở đầu)", i, 0])
        sections[-1][2] += 1
    lines = [f"# Bản đồ cấu trúc: {Path(args.input).name}", "",
             f"Tổng số đoạn: {len(paras)} | Số điều khoản/mục nhận diện: {len(sections)}", "",
             "| # | Tiêu đề | Đoạn bắt đầu | Số đoạn |", "|---|---|---|---|"]
    for n, (h, start, cnt) in enumerate(sections, 1):
        lines.append(f"| {n} | {h[:90]} | {start + 1} | {cnt} |")
    annex = [h for h, _, _ in sections if re.match(r"\s*(SCHEDULE|Schedule|EXHIBIT|Exhibit|APPENDIX|Appendix|ANNEX|Annex|PHỤ LỤC|Phụ lục)", h)]
    lines += ["", f"Phụ lục nhận diện được: {len(annex)}" + (f" ({'; '.join(a[:40] for a in annex)})" if annex else "")]
    refs = sorted(set(re.findall(r"(?:Exhibit|Schedule|Appendix|Annex|Phụ lục)\s+[\dA-Z]+", "\n".join(paras))))
    if refs:
        lines.append("Phụ lục được nhắc tới trong văn bản: " + ", ".join(refs) + " - đối chiếu xem đã có đủ trong file chưa.")
    (out / "structure.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Chia phần theo ranh giới điều khoản
    chunks, cur = [], []
    for _, start, cnt in sections:
        block = paras[start:start + cnt]
        if cur and len(cur) + len(block) > args.max_paras:
            chunks.append(cur)
            cur = []
        while len(block) > args.max_paras:  # điều khoản quá dài: cắt theo đoạn
            chunks.append(block[:args.max_paras])
            block = block[args.max_paras:]
        cur.extend(block)
    if cur:
        chunks.append(cur)
    for old in out.glob("chunk_*.md"):
        old.unlink()
    for n, c in enumerate(chunks, 1):
        (out / f"chunk_{n:02d}.md").write_text("\n\n".join(c) + "\n", encoding="utf-8")

    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Đã trích {len(paras)} đoạn, {len(sections)} điều khoản/mục, chia thành {len(chunks)} phần -> {out}/")


if __name__ == "__main__":
    main()
