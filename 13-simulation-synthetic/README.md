<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M13 — Simulation & Synthetic Data

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [13.1](lessons/13.1-simulator.md) | Simulator | khung |
| [13.2](lessons/13.2-synthetic-data-generation.md) | Synthetic Data Generation | khung |
| [13.3](lessons/13.3-sim-to-real.md) | Sim-to-Real | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-13-01](labs/LAB-13-01.md) | Dựng môi trường mô phỏng có robot và camera, chạy perception node từ M09. | khung |
| [LAB-13-02](labs/LAB-13-02.md) | Sinh dataset synthetic có nhãn tự động. | khung |
| [LAB-13-03](labs/LAB-13-03.md) | Train detector với: chỉ real, chỉ synthetic, trộn; so sánh trên tập test real. | khung |
| [LAB-13-04](labs/LAB-13-04.md) | Xây dựng bộ scenario kiểm thử tự động trong simulator. | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Dùng mô phỏng để tạo dữ liệu, kiểm thử hệ thống trước khi chạy thật và đo khoảng cách sim-to-real. Module mới trong v1.1.

**Tầng:** Elective (khuyến nghị mạnh cho hướng humanoid/automotive) · **Thời lượng:** ~50 giờ · **Cấp độ:** L3–L4 · **Tiên quyết:** M05, M06

## 13.1. Simulator
- Gazebo (robot di động, tích hợp ROS 2).
- Isaac Sim (render photorealistic, sensor RTX, Replicator).
- CARLA (giao thông, automotive).
- Mô phỏng sensor: camera (distortion, noise, motion blur), depth, LiDAR, IMU.

## 13.2. Synthetic Data Generation
- Domain randomization (ánh sáng, texture, vị trí, nhiễu).
- Tự động sinh nhãn (bbox, mask, depth, pose).
- Trộn dữ liệu synthetic và real; tỉ lệ trộn.
- [E] Tạo dữ liệu từ 3D reconstruction (→ §7.6).

## 13.3. Sim-to-Real
- Đo sim-to-real gap.
- Domain adaptation cơ bản.
- Hardware-in-the-loop và software-in-the-loop testing.
- Scenario-based testing (→ áp dụng luồng T3).

**Thực hành bắt buộc**
- Dựng môi trường mô phỏng có robot và camera, chạy perception node từ M09.
- Sinh dataset synthetic có nhãn tự động.
- Train detector với: chỉ real, chỉ synthetic, trộn; so sánh trên tập test real.
- Xây dựng bộ scenario kiểm thử tự động trong simulator.

**Deliverable:** Simulation Test Bench + báo cáo sim-to-real.

**Exit criteria**
- [ ] Bảng so sánh 3 cấu hình dữ liệu trên tập test real.
- [ ] Ít nhất 10 scenario kiểm thử chạy tự động (có thể đưa vào CI).
- [ ] Báo cáo định lượng sim-to-real gap và các yếu tố gây ra.

**Tài liệu tham khảo**
- Tobin et al. – *Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World* (2017).
- Tài liệu Gazebo, NVIDIA Isaac Sim/Replicator, CARLA.
