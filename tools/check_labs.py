#!/usr/bin/env python3
"""Kiểm tra lab có mã: lời giải tham khảo phải đạt, mã nền phải chưa đạt.

    python tools/check_labs.py
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(target: Path, reference: bool):
    env = dict(os.environ, CVM_REFERENCE="1" if reference else "0", PYTHONUTF8="1")
    cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(target)]
    return subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8")


def main():
    failures = 0
    for impl in sorted(ROOT.glob("[0-1][0-9]-*/implementations")):
        for lab in sorted(impl.glob("lab-*")):
            ref, starter = run(lab, True), run(lab, False)
            ok = ref.returncode == 0 and starter.returncode == 1
            failures += not ok
            print(f"{'OK ' if ok else 'LỖI'} {lab.relative_to(ROOT).as_posix()}")
            if ref.returncode != 0:
                print("  lời giải tham khảo không đạt:\n" + ref.stdout[-2000:])
            if starter.returncode != 1:
                print(f"  mã nền phải fail test (mã thoát 1), nhận {starter.returncode}")
    return 1 if failures else 0


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
