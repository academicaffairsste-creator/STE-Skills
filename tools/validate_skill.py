#!/usr/bin/env python3
"""Kiểm tra một (hoặc nhiều) thư mục skill theo cấu trúc chuẩn Agent Skills.

Kiểm tra:
- Có SKILL.md, frontmatter YAML hợp lệ với `name` và `description`.
- `name`: chữ thường, số, gạch nối; tối đa 64 ký tự; trùng tên thư mục.
- `description`: không rỗng, tối đa 1024 ký tự, không chứa thẻ < >.
- Chỉ dùng các thư mục con chuẩn: scripts/, references/, assets/.
- Mọi đường dẫn `scripts/...`, `references/...`, `assets/...` được nhắc trong SKILL.md đều tồn tại.
- Mọi file trong scripts/, references/, assets/ đều được nhắc tới trong SKILL.md (tránh file mồ côi) - cảnh báo.
- SKILL.md dưới 500 dòng (khuyến nghị) - cảnh báo.
- Script Python biên dịch được và chạy `--help` thành công.
- Không nhắc nguồn tham khảo bên ngoài (github, skills.sh...) - lỗi.

Cách dùng:
    python tools/validate_skill.py skills/<ten-skill> [...]      # hoặc: skills/* để kiểm tra tất cả
"""
import py_compile
import re
import subprocess
import sys
from pathlib import Path

ALLOWED_DIRS = {"scripts", "references", "assets"}
FORBIDDEN = re.compile(r"github\.com|skills\.sh|raw\.githubusercontent|phỏng theo|adapted from|based on the .* skill", re.I)


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None, "SKILL.md phải bắt đầu bằng frontmatter '---'"
    end = text.find("\n---", 3)
    if end < 0:
        return None, "Frontmatter không có dòng '---' đóng"
    fm = {}
    for line in text[3:end].strip().splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            fm[m.group(1)] = v
    return fm, None


def check(skill_dir: Path):
    errors, warnings = [], []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"Thiếu SKILL.md"], warnings
    text = skill_md.read_text(encoding="utf-8")
    fm, err = parse_frontmatter(text)
    if err:
        errors.append(err)
        fm = {}
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append("Frontmatter thiếu 'name'")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"name '{name}' phải là chữ thường/số/gạch nối, tối đa 64 ký tự")
    elif name != skill_dir.name:
        errors.append(f"name '{name}' khác tên thư mục '{skill_dir.name}'")
    if not desc:
        errors.append("Frontmatter thiếu 'description'")
    else:
        if len(desc) > 1024:
            errors.append(f"description dài {len(desc)} ký tự (tối đa 1024)")
        if "<" in desc or ">" in desc:
            errors.append("description không được chứa ký tự < >")
    n_lines = text.count("\n") + 1
    if n_lines > 500:
        warnings.append(f"SKILL.md dài {n_lines} dòng (khuyến nghị dưới 500, chuyển chi tiết sang references/)")

    for child in skill_dir.iterdir():
        if child.is_dir() and child.name not in ALLOWED_DIRS and child.name != "__pycache__":
            errors.append(f"Thư mục không chuẩn: {child.name}/ (chỉ dùng scripts/, references/, assets/)")

    mentioned = set(re.findall(r"((?:scripts|references|assets)/[\w\-./]+[\w])", text))
    for m in sorted(mentioned):
        if not (skill_dir / m).exists():
            errors.append(f"SKILL.md nhắc tới '{m}' nhưng file/thư mục không tồn tại")
    all_files = [p for d in ALLOWED_DIRS if (skill_dir / d).exists() for p in (skill_dir / d).rglob("*")
                 if p.is_file() and "__pycache__" not in p.parts]
    for p in all_files:
        rel = p.relative_to(skill_dir).as_posix()
        if not any(rel == m or rel.startswith(m.rstrip("/") + "/") for m in mentioned):
            warnings.append(f"File '{rel}' không được nhắc trong SKILL.md")

    for p in [skill_md] + all_files:
        if p.suffix.lower() in (".md", ".py", ".txt", ".csv", ".yaml", ".yml", ".json"):
            content = p.read_text(encoding="utf-8", errors="ignore")
            if FORBIDDEN.search(content):
                errors.append(f"'{p.relative_to(skill_dir).as_posix()}' có nhắc nguồn bên ngoài: {FORBIDDEN.search(content).group(0)}")

    for py in [p for p in all_files if p.suffix == ".py"]:
        try:
            py_compile.compile(str(py), doraise=True)
        except py_compile.PyCompileError as e:
            errors.append(f"{py.name} lỗi cú pháp: {e.msg}")
            continue
        r = subprocess.run([sys.executable, "-I", str(py), "--help"], capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0:
            errors.append(f"{py.name} --help lỗi: {(r.stderr or r.stdout).strip()[:200]}")
    return errors, warnings


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    total_err = 0
    for arg in sys.argv[1:]:
        d = Path(arg)
        errors, warnings = check(d)
        status = "ĐẠT" if not errors else "CHƯA ĐẠT"
        print(f"== {d.name}: {status} ({len(errors)} lỗi, {len(warnings)} cảnh báo)")
        for e in errors:
            print("   LỖI:", e)
        for w in warnings:
            print("   CẢNH BÁO:", w)
        total_err += len(errors)
    sys.exit(1 if total_err else 0)


if __name__ == "__main__":
    main()
