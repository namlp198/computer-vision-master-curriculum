# Computer Vision Master Curriculum (tiếng Việt)

Giáo trình Computer Vision cho robot di động, xe tự hành và humanoid: từ toán, camera, 2D/3D perception, ước lượng trạng thái đến triển khai real-time trên edge.

- Phiên bản: **1.2** · Core ~1.400 giờ (16–18 tháng, 18–20 giờ/tuần), chuyên sâu thêm ~290–340 giờ
- Stack: Ubuntu 24.04, ROS 2 Jazzy, Python 3.12, C++17/20, JetPack 7.2.x
- Tài liệu gốc: [CURRICULUM.md](CURRICULUM.md) · Lộ trình: [LEARNING-ROADMAP.md](LEARNING-ROADMAP.md) · [Nhật ký thay đổi](CHANGELOG.md)

## Bắt đầu

1. Đọc `CURRICULUM.md` mục 1–3.
2. Xem [env/README.md](env/README.md).
3. Vào [01-math/](01-math/README.md) và làm theo thứ tự bài học, lab.
4. Cuối mỗi module: ghi [Engineering Review](templates/engineering-review-template.md) vào `reports/`.

## Module

| Module | Tên | Bài học | Lab |
|---|---|---:|---:|
| M01 | [Mathematics for Computer Vision](01-math/README.md) | 5 | 5 |
| M02 | [Digital Image Processing](02-image-processing/README.md) | 6 | 5 |
| M03 | [Camera & Imaging System Engineering](03-camera-imaging/README.md) | 6 | 5 |
| M04 | [Machine Learning & Deep Learning](04-ml-dl/README.md) | 5 | 6 |
| M05 | [2D Computer Vision & AI Perception](05-2d-perception/README.md) | 6 | 5 |
| M06 | [ROS 2 for Perception](06-ros2-perception/README.md) | 5 | 6 |
| M07 | [3D Computer Vision](07-3d-vision/README.md) | 6 | 7 |
| M08 | [State Estimation, Localization & Sensor Fusion](08-state-estimation-fusion/README.md) | 7 | 6 |
| M09 | [Robotics Computer Vision](09-robotics-vision/README.md) | 6 | 5 |
| M10 | [CUDA, GPU & Edge AI](10-cuda-edge-ai/README.md) | 5 | 5 |
| M11 | [Real-Time Vision Systems](11-realtime-systems/README.md) | 4 | 5 |
| M12 | [Advanced AI Perception & Spatial Intelligence](12-advanced-perception/README.md) | 4 | 4 |
| M13 | [Simulation & Synthetic Data](13-simulation-synthetic/README.md) | 3 | 4 |
| M14 | [Autonomous Vehicle Computer Vision](14-automotive-vision/README.md) | 5 | 5 |
| M15 | [Humanoid Computer Vision](15-humanoid-vision/README.md) | 5 | 5 |

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `01-…` đến `15-…` | Mỗi module: `README.md` (đề cương), `lessons/`, `labs/`, `implementations/` |
| `tracks/` | 3 luồng xuyên suốt: T1 phần mềm, T2 dữ liệu và nghiên cứu, T3 kiểm định và an toàn |
| `capstone/` | Capstone A (bắt buộc), B và C (tùy chọn) |
| `templates/` | Mẫu bài học, lab, Engineering Review, Definition of Done |
| `datasets/`, `references/`, `env/`, `reports/` | Dataset, tài liệu tham khảo, môi trường và phần cứng, báo cáo |
| `tools/` | Script dựng repo từ `CURRICULUM.md` |

## Trạng thái nội dung

Đã viết đầy đủ: **M01** (5 bài học, 5 lab có mã nền, test, lời giải tham khảo; phần C++ cho LAB-01-01, 01-02, 01-05). M02–M15 còn là khung (chỉ có phạm vi trích từ giáo trình).

Đã kiểm chứng:

- Test Python: lời giải đạt, mã nền chưa đạt, trên Windows (Python 3.12) và WSL2 Ubuntu 24.04; coverage lời giải 100%.
- Test C++: lời giải đạt trên WSL2 (GCC 13). **Chưa build được bằng MSVC.**
- Các đoạn mã Python trong bài học đã chạy.

Chưa chạy: `env/linux/bootstrap.sh` (cần sudo; mới kiểm cú pháp), đoạn C++ Ceres và Sophus minh họa trong bài 1.2, 1.5. Notebook minh họa và phần vẽ hình trong lab do người học tự làm.

## Quy ước

- `CURRICULUM.md` là nguồn chuẩn. Sửa ở đó rồi chạy `python tools/build_repo.py .`; README module, luồng, capstone và các tài liệu trích xuất được sinh lại, bài học/lab đã viết tay được giữ nguyên.
- Tên tệp: chữ thường, không dấu, nối bằng gạch ngang (riêng mã lab viết `LAB-XX-YY`).
