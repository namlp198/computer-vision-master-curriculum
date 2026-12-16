<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M09 — Robotics Computer Vision

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [9.1](lessons/9.1-robot-coordinate-systems.md) | Robot Coordinate Systems | khung |
| [9.2](lessons/9.2-visual-localization-cho-robot.md) | Visual Localization cho Robot | khung |
| [9.3](lessons/9.3-navigation-perception.md) | Navigation Perception | khung |
| [9.4](lessons/9.4-visual-servoing.md) | Visual Servoing | khung |
| [9.5](lessons/9.5-manipulation-perception.md) | Manipulation Perception | khung |
| [9.6](lessons/9.6-robot-perception-integration.md) | Robot Perception Integration | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-09-01](labs/LAB-09-01.md) | Phát hiện obstacle từ RGB-D/stereo. | khung |
| [LAB-09-02](labs/LAB-09-02.md) | Phân loại ground và obstacle; phát hiện bậc và hố. | khung |
| [LAB-09-03](labs/LAB-09-03.md) | Tạo costmap layer cho Nav2 và chạy navigation demo (mô phỏng hoặc robot thật). | khung |
| [LAB-09-04](labs/LAB-09-04.md) | Xây dựng terrain/traversability estimation cơ bản. | khung |
| [LAB-09-05](labs/LAB-09-05.md) | Đo end-to-end latency từ sensor đến robot decision. | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Chuyển CV thành năng lực cảm nhận và hành động của robot.

**Tầng:** Core · **Thời lượng:** ~90 giờ · **Cấp độ:** L3 · **Tiên quyết:** M05, M07, M08

## 9.1. Robot Coordinate Systems
- world, map, odom, base_link (→ REP 105).
- Camera optical frame và sensor frame.
- tf2 (→ áp dụng M06), extrinsic calibration (→ áp dụng §8.5).
- Transform tree validation (kiểm tra tự động khi khởi động).

## 9.2. Visual Localization cho Robot
- Dùng output VO/VIO/SLAM (→ M08) trong hệ robot.
- Xử lý mất tracking, relocalization, chuyển trạng thái an toàn.
- Công bố uncertainty cho navigation stack.

## 9.3. Navigation Perception
- Obstacle detection.
- Free-space detection.
- Ground/terrain segmentation.
- Traversability estimation (độ dốc, độ nhám, bậc).
- Slope and step detection; negative obstacle detection (hố, mép).
- Dynamic obstacle tracking.
- Semantic costmap; costmap layer cho Nav2.
- Fail-safe behavior khi perception mất dữ liệu.

## 9.4. Visual Servoing
- Image-based và position-based visual servoing.
- Feature error, interaction matrix.
- Closed-loop control.
- Stability và ảnh hưởng của latency.

## 9.5. Manipulation Perception
- Object pose estimation; 6D pose estimation.
- Grasp point detection.
- Hand-eye calibration (→ áp dụng §3.4).
- Bin picking.
- Visual feedback for grasping.
- Occlusion reasoning.

## 9.6. Robot Perception Integration
- Perception outputs to Nav2/manipulation stack.
- Diagnostics và sensor health.
- Bố trí sensor trên robot: vùng mù, che khuất bởi thân robot.

**Thực hành bắt buộc**
- Phát hiện obstacle từ RGB-D/stereo.
- Phân loại ground và obstacle; phát hiện bậc và hố.
- Tạo costmap layer cho Nav2 và chạy navigation demo (mô phỏng hoặc robot thật).
- Xây dựng terrain/traversability estimation cơ bản.
- Đo end-to-end latency từ sensor đến robot decision.

**Deliverable:** Robot Perception Package tích hợp ROS 2 + Nav2.

**Exit criteria**
- [ ] Recall ≥ 95% với vật cản cao ≥ 10 cm trong vùng 0.3–4 m trên tập test có nhãn; false positive rate được báo cáo.
- [ ] Phát hiện được negative obstacle (hố/mép) ≥ 15 cm trong vùng làm việc đã khai báo.
- [ ] Latency sensor → costmap p99 < 150 ms (điều chỉnh theo tốc độ robot, có giải thích).
- [ ] Robot (sim hoặc thật) dừng/giảm tốc an toàn khi mất dữ liệu camera > ngưỡng timeout.

**Tài liệu tham khảo**
- B. Siciliano & O. Khatib (eds.) – *Springer Handbook of Robotics*.
- F. Chaumette & S. Hutchinson – *Visual Servo Control, Part I & II* (IEEE RAM, 2006–2007).
- Hodaň et al. – BOP benchmark cho 6D pose estimation.
- Nav2 documentation – costmap plugins.
