"""
One-command submission packager for Vinay Singh.

Usage:
  python submit.py          # Creates vinay_singh_answers.zip (always works)
  python submit.py --push   # Also commits & pushes to branch submission/vinay-singh
"""

import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ZIP_NAME = "vinay_singh_answers.zip"
BRANCH = "submission/vinay-singh"


def make_zip():
    zip_path = ROOT / ZIP_NAME
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for item in sorted(ROOT.rglob("*")):
            if not item.is_file():
                continue
            rel = item.relative_to(ROOT)
            if rel.name == ZIP_NAME or ".git" in rel.parts or ".venv" in rel.parts or "__pycache__" in rel.parts:
                continue
            zf.write(item, arcname=str(rel))
    print(f"[OK] Created archive: {zip_path.name} ({zip_path.stat().st_size:,} bytes)")


def push_to_github():
    cmds = [
        ["git", "checkout", "-B", BRANCH],
        ["git", "add", "."],
        ["git", "commit", "-m", "Recorded live interview answers - Vinay Singh"],
        ["git", "push", "-u", "origin", BRANCH],
    ]
    for cmd in cmds:
        res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if res.returncode != 0 and "nothing to commit" not in (res.stdout + res.stderr):
            print(f"[WARN] Command failed: {' '.join(cmd)}")
            print((res.stderr or res.stdout).strip())
            return
    print(f"[OK] Pushed answers to GitHub branch: {BRANCH}")


if __name__ == "__main__":
    make_zip()
    if "--push" in sys.argv:
        push_to_github()
