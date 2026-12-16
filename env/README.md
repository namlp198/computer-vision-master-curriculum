# Môi trường

Phiên bản stack chuẩn nằm ở `CURRICULUM.md` mục 3.2: Ubuntu 24.04, ROS 2 Jazzy, Python 3.12, JetPack 7.2.x.

| Nền | Dùng cho |
|---|---|
| Windows 10/11 + WSL2 (Ubuntu 24.04) | M01, M02, M04, M05 và các bài không cần phần cứng |
| Ubuntu 24.04 trên máy thật | Camera, ROS 2 với sensor, đo latency, GPU |
| Jetson Orin | M10, M11, Capstone A v1 |

Số đo latency/throughput trong WSL2 không đại diện cho máy thật; ghi rõ nền đo trong báo cáo.

## Dựng môi trường (M01)

| Nền | Lệnh (từ thư mục gốc repo) |
|---|---|
| Windows | `powershell -ExecutionPolicy Bypass -File env\windows\setup.ps1` |
| Ubuntu 24.04 / WSL2 | `bash env/linux/bootstrap.sh` |

Thư viện Python: [requirements-m01.txt](requirements-m01.txt). Kiểm tra: `python tools/check_labs.py`.

Phần C++ nên build trên Ubuntu/WSL2 (đã kiểm chứng); trên Windows chưa kiểm chứng với MSVC. Nếu repo đã có `.venv` tạo từ Windows, trong WSL đặt `VENV=~/venvs/cv` trước khi chạy `bootstrap.sh`.

Phần cứng theo phase: [hardware.md](hardware.md).
