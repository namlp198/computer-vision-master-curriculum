#!/usr/bin/env bash
# Dựng môi trường M01 trên Ubuntu 24.04 (máy thật hoặc WSL2): bash env/linux/bootstrap.sh
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
VENV="${VENV:-$ROOT/.venv}"

sudo apt-get update
sudo apt-get install -y build-essential cmake git python3-venv python3-pip

# .venv do Windows tạo không dùng được trong WSL: khi đó đặt VENV=~/venvs/cv
if [ -d "$VENV" ] && [ ! -x "$VENV/bin/python" ]; then
  echo "$VENV không phải venv Linux. Chạy lại: VENV=~/venvs/cv bash env/linux/bootstrap.sh" >&2
  exit 1
fi
[ -x "$VENV/bin/python" ] || python3 -m venv "$VENV"
"$VENV/bin/pip" install -r "$ROOT/env/requirements-m01.txt"
echo "Xong. Kích hoạt: source $VENV/bin/activate"
