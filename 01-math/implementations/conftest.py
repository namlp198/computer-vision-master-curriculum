"""Chọn mã được test: mặc định mã của bạn (lab-01-*), CVM_REFERENCE=1 dùng lời giải."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).parent

if os.environ.get("CVM_REFERENCE") == "1":
    dirs = [ROOT / "reference"]
else:
    dirs = sorted(ROOT.glob("lab-01-*"))

for d in dirs:
    sys.path.insert(0, str(d))
