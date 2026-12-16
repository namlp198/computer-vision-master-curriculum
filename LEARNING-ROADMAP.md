<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Lộ trình học

## Lộ trình theo phase

Giả định **~20 giờ/tuần (~85 giờ/tháng)**. Nếu chỉ có 10–12 giờ/tuần, thời gian kéo dài gần gấp đôi — nên giữ nguyên thứ tự và cắt bớt mục [E]/[A], không bỏ exit criteria.

| Phase | Thời gian | Module | Luồng xuyên suốt | Capstone | Giờ | Đầu ra |
|---|---|---|---|---|---:|---|
| **1 – Foundation** | Tháng 1–3 | M01, M02, M03 | T1.1 | — | ~260 | L1 |
| **2 – 2D AI Perception** | Tháng 4–6 | M04, M05 | T1.2, T2.1, T3.1 | — | ~280 | L2 |
| **3 – 3D, Estimation & Robotics** | Tháng 7–12 | M06, M07, M08, M09 | T1.3, T2.2, T2.3, T3.2 | Capstone A v0 (trên PC/rosbag/sim) | ~510 | L3 |
| **4 – Edge, Real-time & Production** | Tháng 13–16 | M10, M11 | T1.3, T1.4, T2.4, T3.3, T3.4 | Capstone A v1 (trên phần cứng đích) | ~360 | L4 |
| **5 – Specialization** (tuỳ chọn) | Tháng 17–20+ | M12, M13, M14 *hoặc* M15 | T2.3 | Capstone B *hoặc* C | ~290–340 | Hướng tới L5 |

**Điều kiện chuyển phase:** chỉ sang phase tiếp theo khi mọi module Core của phase hiện tại đã đạt exit criteria và mốc bắt buộc của các luồng trong phase đó đã hoàn thành.

## Cách học mỗi tuần

- 20%: đọc lý thuyết và ghi chú.
- 50%: coding/thực hành.
- 20%: thí nghiệm, đo lường và phân tích lỗi.
- 10%: viết tài liệu, review và tổng kết.

Cuối mỗi tuần: commit, cập nhật nhật ký học (đã làm gì, đo được gì, vướng ở đâu). Cuối mỗi module: **Engineering Review** — tự trình bày lại module trong 15 phút như đang review với đồng nghiệp, đối chiếu từng exit criterion.

## Checklist tiến độ

Sao chép sang `reports/progress.md` rồi đánh dấu.

## Phase 1 – Foundation
- [ ] M01 Mathematics — exit criteria đạt.
- [ ] M02 Digital Image Processing — exit criteria đạt.
- [ ] M03 Camera & Imaging — exit criteria đạt.
- [ ] T1.1 — repo, tests, CMake.

## Phase 2 – 2D AI Perception
- [ ] M04 ML & DL — exit criteria đạt.
- [ ] M05 2D Perception — exit criteria đạt.
- [ ] T1.2 — package, CI, Docker.
- [ ] T2.1 — dataset versioning, experiment tracking.
- [ ] T3.1 — model evaluation, calibration, leakage.

## Phase 3 – 3D, Estimation & Robotics
- [ ] M06 ROS 2 for Perception.
- [ ] M07 3D Computer Vision.
- [ ] M08 State Estimation & Sensor Fusion.
- [ ] M09 Robotics Computer Vision.
- [ ] T2.2, T2.3 (bắt đầu), T3.2.
- [ ] Capstone A v0.

## Phase 4 – Edge, Real-time & Production
- [ ] M10 CUDA, GPU & Edge AI.
- [ ] M11 Real-Time Vision Systems.
- [ ] T1.3, T1.4, T2.4, T3.3, T3.4.
- [ ] Capstone A v1 — đạt Definition of Done.

## Phase 5 – Specialization (tuỳ chọn)
- [ ] M12 Advanced AI Perception.
- [ ] M13 Simulation & Synthetic Data.
- [ ] M14 Automotive **hoặc** M15 Humanoid.
- [ ] Capstone B **hoặc** C.
