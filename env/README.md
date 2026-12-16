# Môi trường

Phiên bản stack chuẩn nằm ở `CURRICULUM.md` mục 3.2: Ubuntu 24.04, ROS 2 Jazzy, Python 3.12, JetPack 7.2.x.

| Nền | Dùng cho |
|---|---|
| Windows 10/11 + WSL2 (Ubuntu 24.04) | M01, M02, M04, M05 và các bài không cần phần cứng |
| Ubuntu 24.04 trên máy thật | Camera, ROS 2 với sensor, đo latency, GPU |
| Jetson Orin | M10, M11, Capstone A v1 |

Số đo latency/throughput trong WSL2 không đại diện cho máy thật; ghi rõ nền đo trong báo cáo.

**Chưa có script dựng môi trường.** Sẽ thêm `env/windows/` và `env/linux/` cùng lúc với nội dung M01.

Phần cứng theo phase: [hardware.md](hardware.md).
