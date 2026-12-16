<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# CAPSTONE B – Autonomous Vehicle Perception (tuỳ chọn)

**Mục tiêu:** Xây dựng pipeline perception đa camera cho môi trường giao thông. **Tiên quyết:** Capstone A v1, M14.

### Chức năng
- Multi-camera calibration.
- Lane/drivable-area detection.
- Vehicle/pedestrian/cyclist detection.
- Multi-object tracking.
- BEV visualization.
- Camera–LiDAR fusion.
- Object motion estimation.
- Dataset replay và evaluation; kiểm thử scenario trong CARLA (→ M13).

### Tiêu chí đánh giá
- Chỉ số theo protocol dataset (mAP/NDS, IoU).
- Tracking metrics (AMOTA/HOTA).
- Latency.
- Camera synchronization.
- Robustness ban ngày/ban đêm/mưa.
- Failure analysis + mô tả ODD.

**Kết quả:** Automotive Perception Prototype.
