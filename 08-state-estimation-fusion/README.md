<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M08 — State Estimation, Localization & Sensor Fusion

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [8.1](lessons/8.1-bayesian-filtering.md) | Bayesian Filtering | khung |
| [8.2](lessons/8.2-factor-graph-va-smoothing.md) | Factor Graph và Smoothing | khung |
| [8.3](lessons/8.3-visual-odometry-vio-va-visual-slam.md) | Visual Odometry, VIO và Visual SLAM | khung |
| [8.4](lessons/8.4-gnss-rtk-va-global-localization.md) | GNSS/RTK và Global Localization | khung |
| [8.5](lessons/8.5-multi-sensor-calibration-va-synchronization.md) | Multi-Sensor Calibration và Synchronization | khung |
| [8.6](lessons/8.6-camera-lidar-fusion.md) | Camera–LiDAR Fusion | khung |
| [8.7](lessons/8.7-danh-gia.md) | Đánh giá | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-08-01](labs/LAB-08-01.md) | Cài EKF fusion IMU + wheel odometry + GNSS/RTK (dữ liệu thật hoặc dataset); xử lý tình huống mất RTK fix. | khung |
| [LAB-08-02](labs/LAB-08-02.md) | Chạy và đánh giá một hệ VIO (VINS-Fusion hoặc OpenVINS) trên EuRoC. | khung |
| [LAB-08-03](labs/LAB-08-03.md) | Xây dựng pose graph nhỏ bằng GTSAM có loop closure. | khung |
| [LAB-08-04](labs/LAB-08-04.md) | Thực hiện camera–IMU và camera–LiDAR calibration. | khung |
| [LAB-08-05](labs/LAB-08-05.md) | Đo time offset giữa các sensor trên hệ thống thật. | khung |
| [LAB-08-06](labs/LAB-08-06.md) | Tạo fusion demo chiếu point cloud lên ảnh và gắn độ sâu cho bounding box 2D. | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Ước lượng pose và trạng thái của robot/xe từ camera, IMU, LiDAR, wheel odometry và GNSS/RTK; hiểu và đánh giá VO/VIO/SLAM. Module mới — gộp các phần rải rác ở v1.0 (1.3 Kalman, 6.5, 6.6, 8.2) và bổ sung GNSS/RTK.

**Tầng:** Core · **Thời lượng:** ~130 giờ · **Cấp độ:** L3 · **Tiên quyết:** M01, M07

## 8.1. Bayesian Filtering
- Bayes filter.
- Kalman filter (dạy chính ở đây), Extended KF, Unscented KF.
- Error-state KF cho IMU.
- Tuning covariance; kiểm tra tính nhất quán (NEES, NIS).
- [A] Particle filter.

## 8.2. Factor Graph và Smoothing
- Biểu diễn bài toán ước lượng dưới dạng factor graph.
- Batch optimization và incremental smoothing (iSAM2).
- Sliding-window optimization, marginalization.
- GTSAM (hoặc g2o) ở mức sử dụng.

## 8.3. Visual Odometry, VIO và Visual SLAM
- Feature-based VO; direct và semi-direct methods.
- Feature tracking, optical flow (→ áp dụng §7.4).
- Keyframes.
- Pose estimation (PnP, essential matrix).
- Bundle adjustment.
- Loop closure, place recognition (bag-of-words, learned descriptors).
- Visual-inertial odometry; IMU preintegration.
- Monocular scale ambiguity.
- Map representation (sparse, dense, semantic).
- Hệ thống tham khảo: ORB-SLAM3, VINS-Fusion, OpenVINS; [A] LiDAR-inertial (FAST-LIO2) để so sánh.

## 8.4. GNSS/RTK và Global Localization
- GNSS fundamentals: pseudorange, sai số, multipath, DOP.
- RTK: base/rover, fix/float, NTRIP.
- Hệ toạ độ: WGS84, ECEF, ENU, UTM; chuyển đổi.
- Fusion GNSS với odometry/IMU; xử lý mất fix, nhảy vị trí.
- Visual localization against a map; relocalization.
- Localization uncertainty và cách công bố covariance cho hệ thống phía sau.

## 8.5. Multi-Sensor Calibration và Synchronization
- Camera–IMU calibration (Kalibr).
- Camera–LiDAR extrinsic calibration (target-based và targetless).
- Time synchronization: hardware trigger, PPS, PTP (IEEE 1588), ước lượng time offset.
- Kiểm chứng calibration: chiếu point cloud lên ảnh, kiểm tra cạnh vật.

## 8.6. Camera–LiDAR Fusion
- Projection of point cloud into image.
- Early, middle và late fusion.
- Object-level fusion.
- Uncertainty và failure cases (lệch thời gian, lệch calibration, che khuất khác nhau giữa hai sensor).

## 8.7. Đánh giá
- ATE, RPE; công cụ evo.
- Drift theo quãng đường.
- Đánh giá trên dataset chuẩn và trên rosbag tự ghi.

**Thực hành bắt buộc**
- Cài EKF fusion IMU + wheel odometry + GNSS/RTK (dữ liệu thật hoặc dataset); xử lý tình huống mất RTK fix.
- Chạy và đánh giá một hệ VIO (VINS-Fusion hoặc OpenVINS) trên EuRoC.
- Xây dựng pose graph nhỏ bằng GTSAM có loop closure.
- Thực hiện camera–IMU và camera–LiDAR calibration.
- Đo time offset giữa các sensor trên hệ thống thật.
- Tạo fusion demo chiếu point cloud lên ảnh và gắn độ sâu cho bounding box 2D.

**Deliverable:** Localization & Fusion Package (ROS 2) kèm báo cáo đánh giá quỹ đạo và calibration.

**Exit criteria**
- [ ] EKF có NEES/NIS nằm trong khoảng tin cậy chi-square trên dữ liệu mô phỏng.
- [ ] Báo cáo ATE/RPE của VIO trên ít nhất 2 chuỗi EuRoC, so với kết quả công bố.
- [ ] Pose graph có loop closure giảm ATE so với không có loop closure (có số liệu).
- [ ] Chiếu LiDAR lên ảnh lệch cạnh vật < 3 px ở khoảng cách làm việc chính.
- [ ] Time offset giữa các sensor được đo và bù; sai lệch còn lại được ghi trong báo cáo (mục tiêu < 5 ms; < 1 ms nếu có PTP/trigger phần cứng).
- [ ] Bộ fusion GNSS xử lý được mất fix 30 giây mà không nhảy vị trí vượt ngưỡng đặt ra.

**Tài liệu tham khảo**
- Thrun, Burgard, Fox – *Probabilistic Robotics*.
- T. Barfoot – *State Estimation for Robotics*.
- F. Dellaert & M. Kaess – *Factor Graphs for Robot Perception* (2017).
- Forster et al. – *On-Manifold Preintegration for Real-Time Visual-Inertial Odometry* (2017).
- Campos et al. – ORB-SLAM3 (2021); Qin et al. – VINS-Mono (2018).
- P. Groves – *Principles of GNSS, Inertial, and Multisensor Integrated Navigation Systems*.
- Bài giảng của Cyrill Stachniss (Mobile Sensing and Robotics, SLAM course).
