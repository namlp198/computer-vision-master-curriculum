<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# CAPSTONE A – Autonomous Robot Perception (bắt buộc)

**Mục tiêu:** Xây dựng hệ thống perception cho robot di động hoạt động indoor/outdoor.

**Thời lượng:** ~150 giờ · **v0** (Phase 3): chạy trên PC với rosbag/simulator · **v1** (Phase 4): chạy trên phần cứng đích

### Phần cứng tham chiếu
- Edge computer: NVIDIA Jetson Orin NX 16GB (hoặc Orin Nano/AGX tuỳ ngân sách).
- Stereo/RGB-D camera có SDK Linux tốt và hỗ trợ đồng bộ (ví dụ dòng ZED X, RealSense hoặc tương đương).
- 3D LiDAR (ví dụ Livox Mid-360 hoặc tương đương).
- IMU (tích hợp trong camera/LiDAR hoặc rời).
- GNSS/RTK receiver cho bài toán outdoor.
- Robot platform (bánh, xích hoặc chân) chạy ROS 2.

### Chức năng
- Camera acquisition + image quality monitoring.
- Object detection.
- Ground/obstacle segmentation; negative obstacle.
- Depth-to-point-cloud.
- Terrain/traversability estimation.
- Localization fusion (VIO/LIO + GNSS/RTK khi outdoor).
- Camera–LiDAR fusion.
- ROS 2 perception nodes + costmap layer cho Nav2.
- Sensor health monitoring và safe degradation.

### Tiêu chí đánh giá
| Nhóm | Chỉ số | Mục tiêu gợi ý |
|---|---|---|
| Perception | Recall vật cản ≥ 10 cm trong vùng làm việc | ≥ 95% |
| Perception | mAP detection trên dữ liệu thực | báo cáo + so baseline |
| Localization | ATE trên tuyến thử | báo cáo; outdoor có RTK: < 0.2 m |
| Real-time | Latency sensor → costmap p50/p95/p99 | p99 < 150 ms |
| Resource | CPU/GPU/RAM trên Jetson | còn ≥ 20% dư cho các tác vụ khác |
| Robustness | Hiệu năng theo điều kiện ánh sáng | báo cáo tách nhóm |
| Reliability | Chạy liên tục | ≥ 8 giờ không lỗi |
| Recovery | Mất camera/node → trạng thái an toàn | < 1 s phát hiện; tự phục hồi |

**Kết quả:** Một Robot Perception Stack có thể tích hợp vào robot thật, đáp ứng Definition of Done (§9.1).
