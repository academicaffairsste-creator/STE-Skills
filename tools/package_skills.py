#!/usr/bin/env python3
"""Đóng gói skill thành file zip trong dist/ (thư mục skill nằm ngay gốc zip, bỏ __pycache__).

Cách dùng:
    python tools/package_skills.py <ten-skill> [<ten-skill> ...]   # tên thư mục trong skills/
    python tools/package_skills.py --all        # mọi skill trong thư mục skills/
"""
import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def package(skill_dir: Path) -> int:
    out = ROOT / "dist" / f"{skill_dir.name}.zip"
    out.parent.mkdir(exist_ok=True)
    files = sorted(p for p in skill_dir.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.relative_to(skill_dir.parent).as_posix())
    with zipfile.ZipFile(out) as z:
        bad = z.testzip()
        if bad:
            sys.exit(f"Zip lỗi: {bad}")
        if f"{skill_dir.name}/SKILL.md" not in z.namelist():
            sys.exit(f"{out.name} thiếu SKILL.md ở gốc thư mục skill")
    return len(files)


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skills", nargs="*")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    dirs = [p for p in SKILLS.iterdir() if (p / "SKILL.md").exists()] if args.all else [SKILLS / s for s in args.skills]
    if not dirs:
        sys.exit("Chưa chọn skill nào.")
    for d in sorted(dirs):
        if not (d / "SKILL.md").exists():
            sys.exit(f"{d.name}: không có SKILL.md")
        print(f"{d.name}.zip: {package(d)} file")


if __name__ == "__main__":
    main()
