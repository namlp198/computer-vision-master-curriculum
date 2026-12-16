<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Phần cứng

Không cần mua toàn bộ phần cứng ngay từ đầu. Mua theo phase:

| Phase | Nhóm | Phần cứng tham chiếu | Mục đích |
|---|---|---|---|
| 1 | Basic camera | USB camera/UVC | Image processing, 2D CV |
| 1 | Industrial camera | GigE Vision hoặc USB3 Vision có trigger | Exposure, trigger, industrial acquisition |
| 1 | Calibration tools | ChArUco in trên nền cứng phẳng, tripod | Camera calibration |
| 1–2 | Lighting | LED bar/ring | Image quality và industrial vision |
| 2 | GPU workstation | NVIDIA GPU ≥ 12 GB VRAM | Training, profiling, experiments |
| 3 | Depth/Stereo camera | RGB-D hoặc stereo có IMU | Depth, point cloud, VIO |
| 3 | LiDAR | 2D/3D LiDAR | Sensor fusion, robot perception |
| 3 | GNSS/RTK | Receiver RTK + nguồn hiệu chỉnh (base hoặc NTRIP) | Localization outdoor |
| 4 | Edge AI | Jetson Orin Nano/NX | Edge deployment |
| 4 | Đo công suất | Đồng hồ đo công suất DC | Benchmark năng lượng |

**Nguyên tắc chọn thiết bị**
- Ưu tiên có SDK, tài liệu kỹ thuật và driver Linux/ROS 2 tốt.
- Kiểm tra khả năng truy cập raw data và điều khiển exposure/gain.
- Kiểm tra timestamp, hardware trigger, PPS/PTP và synchronization.
- Tính trước bandwidth, nguồn cấp, nhiệt và EMI.
- Với sản phẩm thương mại, đánh giá vòng đời sản phẩm, độ sẵn có và điều kiện môi trường.
