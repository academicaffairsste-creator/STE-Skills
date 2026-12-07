#!/usr/bin/env python3
"""Làm sạch bản ghi cuộc họp và thống kê người nói.

Hỗ trợ: .vtt, .srt, .txt, .md, .docx (cần python-docx).
- Bỏ dòng WEBVTT, số thứ tự phụ đề, mốc thời gian.
- Nhận dạng người nói dạng "Tên: nội dung", "[Tên] nội dung" hoặc "<v Tên>nội dung</v>".
- Gộp các câu liên tiếp của cùng một người nói.
- In thống kê: số lượt nói, số chữ của từng người.

Cách dùng:
    python clean_transcript.py <file_vao> [-o file_ra.txt]
"""
import argparse
import re
import sys
from collections import OrderedDict
from pathlib import Path

TIME_RE = re.compile(r"^\s*\d{1,2}:\d{2}(:\d{2})?([.,]\d{1,3})?\s*-->\s*\d{1,2}:\d{2}(:\d{2})?([.,]\d{1,3})?.*$")
INLINE_TIME_RE = re.compile(r"^\s*[\[(]?\d{1,2}:\d{2}(:\d{2})?[\])]?\s*")
VOICE_RE = re.compile(r"^<v\s+([^>]+)>(.*?)(</v>)?$")
BRACKET_SPK_RE = re.compile(r"^\[([^\]]{1,40})\]\s*(.+)$")
COLON_SPK_RE = re.compile(r"^([^\s:][^:]{0,39}?)\s*:\s+(.+)$")
TAG_RE = re.compile(r"</?[^>]+>")


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        try:
            import docx  # type: ignore
        except ImportError:
            sys.exit("Cần cài python-docx để đọc .docx: pip install python-docx")
        return "\n".join(p.text for p in docx.Document(str(path)).paragraphs)
    for enc in ("utf-8-sig", "utf-16", "cp1258"):
        try:
            return path.read_text(encoding=enc)
        except (UnicodeDecodeError, UnicodeError):
            continue
    sys.exit(f"Không đọc được file {path} (mã hoá không hỗ trợ)")


def looks_like_speaker(name: str) -> bool:
    # Tránh nhận nhầm "Lưu ý: ...", "Ví dụ: ..." là tên người nói
    words = name.split()
    if not words or len(words) > 5:
        return False
    if any(ch.isdigit() for ch in name) and not name.lower().startswith(("speaker", "người nói")):
        return False
    return name[0].isupper() or name.lower().startswith(("speaker", "người nói"))


def parse(lines):
    turns = []  # list of [speaker, text]
    for raw in lines:
        line = raw.strip()
        if not line or line.upper().startswith("WEBVTT") or line.startswith("NOTE"):
            continue
        if line.isdigit() or TIME_RE.match(line):
            continue
        line = INLINE_TIME_RE.sub("", line)
        speaker, text = None, line
        m = VOICE_RE.match(line)
        if m:
            speaker, text = m.group(1).strip(), m.group(2)
        else:
            m = BRACKET_SPK_RE.match(line) or COLON_SPK_RE.match(line)
            if m and looks_like_speaker(m.group(1).strip()):
                speaker, text = m.group(1).strip(), m.group(2)
        text = TAG_RE.sub("", text).strip()
        if not text:
            continue
        if speaker is None:
            speaker = turns[-1][0] if turns else "Chưa rõ"
        if turns and turns[-1][0] == speaker:
            turns[-1][1] += " " + text
        else:
            turns.append([speaker, text])
    return turns


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", help="File kết quả (mặc định in ra màn hình)")
    args = ap.parse_args()

    turns = parse(read_text(Path(args.input)).splitlines())
    out = "\n\n".join(f"{s}: {t}" for s, t in turns)
    if args.output:
        Path(args.output).write_text(out + "\n", encoding="utf-8")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(out)

    stats = OrderedDict()
    for s, t in turns:
        st = stats.setdefault(s, [0, 0])
        st[0] += 1
        st[1] += len(t.split())
    total_words = sum(v[1] for v in stats.values()) or 1
    report = ["", "=== THỐNG KÊ NGƯỜI NÓI ===", f"Tổng số lượt nói: {len(turns)} | Tổng số chữ: {total_words}"]
    for s, (n, w) in sorted(stats.items(), key=lambda kv: -kv[1][1]):
        report.append(f"- {s}: {n} lượt, {w} chữ ({w * 100 // total_words}%)")
    if total_words < 300:
        report.append("CẢNH BÁO: bản ghi rất ngắn, có thể bị thiếu hoặc bị cắt.")
    if any(s.lower().startswith(("speaker", "người nói", "chưa rõ")) for s in stats):
        report.append("LƯU Ý: có nhãn người nói chung chung, cần đối chiếu với danh sách tham dự.")
    sys.stderr.reconfigure(encoding="utf-8")
    print("\n".join(report), file=sys.stderr)


if __name__ == "__main__":
    main()
