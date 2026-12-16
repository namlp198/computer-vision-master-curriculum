<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M14 — Autonomous Vehicle Computer Vision

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [14.1](lessons/14.1-automotive-camera-systems.md) | Automotive Camera Systems | khung |
| [14.2](lessons/14.2-road-perception.md) | Road Perception | khung |
| [14.3](lessons/14.3-3d-automotive-perception.md) | 3D Automotive Perception | khung |
| [14.4](lessons/14.4-tracking-va-prediction.md) | Tracking và Prediction | khung |
| [14.5](lessons/14.5-system-safety.md) | System Safety | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-14-01](labs/LAB-14-01.md) | Train/evaluate road object detector. | khung |
| [LAB-14-02](labs/LAB-14-02.md) | Lane/drivable-area segmentation. | khung |
| [LAB-14-03](labs/LAB-14-03.md) | Multi-object tracking 3D trên nuScenes (tập mini). | khung |
| [LAB-14-04](labs/LAB-14-04.md) | BEV visualization hoặc multi-camera fusion demo. | khung |
| [LAB-14-05](labs/LAB-14-05.md) | Phân tích failure cases trong điều kiện xấu. | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Hiểu kiến trúc perception của xe tự hành và các vấn đề đặc thù của môi trường giao thông.

**Tầng:** Elective · **Thời lượng:** ~80 giờ · **Cấp độ:** L4–L5 · **Tiên quyết:** M07, M08, M10

## 14.1. Automotive Camera Systems
- Front, rear, side và surround-view cameras.
- Multi-camera calibration (→ áp dụng §3.4, §8.5).
- Camera synchronization.
- HDR, LED flicker và challenging illumination.
- Camera placement và FOV coverage.

## 14.2. Road Perception
- Lane detection; road segmentation; drivable area.
- Traffic sign/light detection.
- Vehicle, pedestrian, cyclist detection.
- Road boundary và curb detection.

## 14.3. 3D Automotive Perception
- 3D object detection.
- Bird's-eye view (BEV); multi-camera BEV (ví dụ BEVFormer).
- LiDAR-camera fusion (→ áp dụng §8.6).
- Occupancy networks.
- Free-space và obstacle representation.

## 14.4. Tracking và Prediction
- Multi-object tracking 3D (→ áp dụng §5.4, §8.1).
- Object motion estimation.
- Trajectory prediction; interaction modeling.
- Temporal consistency.

## 14.5. System Safety
- Sensor degradation; occlusion; night/rain/fog.
- False positive/negative và hệ quả.
- Redundancy; confidence calibration.
- Operational Design Domain (ODD).
- Logging và replay.
- [A] ISO 26262 (functional safety), ISO 21448 – SOTIF (an toàn của chức năng dự kiến).

**Thực hành bắt buộc**
- Train/evaluate road object detector.
- Lane/drivable-area segmentation.
- Multi-object tracking 3D trên nuScenes (tập mini).
- BEV visualization hoặc multi-camera fusion demo.
- Phân tích failure cases trong điều kiện xấu.

**Deliverable:** Automotive Perception Prototype.

**Exit criteria**
- [ ] Báo cáo chỉ số theo protocol chính thức của dataset (ví dụ NDS/mAP của nuScenes) trên tập con đã chọn.
- [ ] Phân tích hiệu năng tách theo ngày/đêm/mưa, có số liệu từng nhóm.
- [ ] Viết mô tả ODD cho prototype và liệt kê các tình huống nằm ngoài ODD.

**Tài liệu tham khảo**
- Caesar et al. – nuScenes (2020); Sun et al. – Waymo Open Dataset (2020).
- Li et al. – BEVFormer (2022).
- ISO 26262; ISO 21448 (SOTIF).
