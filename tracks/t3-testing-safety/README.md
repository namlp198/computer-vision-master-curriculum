<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# T3 — Testing, Validation & Safety

**Mục tiêu:** Xây dựng phương pháp chứng minh hệ thống hoạt động đúng trong phạm vi yêu cầu.

**Tầng:** Core · **Thời lượng:** ~70 giờ, chia theo phase

| Giai đoạn | Phase | Nội dung | Mốc bắt buộc |
|---|---|---|---|
| **T3.1** | 2 | Model evaluation: precision, recall, F1, mAP, IoU, ROC/PR, calibration (ECE, reliability diagram), confidence threshold, class-wise metrics, dataset bias; dataset validation: leakage, label quality, coverage, domain shift | Báo cáo đánh giá M05 có calibration curve và kiểm tra leakage |
| **T3.2** | 3 | Golden datasets, regression benchmark, deterministic evaluation, replay rosbag; edge-case dataset | Regression suite cho perception chạy trong CI |
| **T3.3** | 4 | System evaluation: end-to-end latency, throughput, availability, recovery time, false alarm rate, miss rate; field validation: day/night, indoor/outdoor, rain/fog/dust/glare, motion/vibration, temperature, long-duration test; reproducible test procedure | Test plan + field validation report cho Capstone A |
| **T3.4** | 4 | Safety-oriented design: hazard identification, FMEA, confidence-aware behavior, sensor health monitoring, fail-safe/fail-operational, human override, audit logs; [A] tiêu chuẩn: ISO 3691-4 (xe tự hành công nghiệp), ISO 13482 (robot phục vụ cá nhân), ISO 26262/ISO 21448 (ô tô), UL 4600 | FMEA cấp hệ thống + validation report trước release Capstone A |

**Tài liệu tham khảo**
- Guo et al. – *On Calibration of Modern Neural Networks* (2017).
- AIAG & VDA – *FMEA Handbook*.
- Các tiêu chuẩn ISO 3691-4, ISO 13482, ISO 26262, ISO 21448, UL 4600 (mức tổng quan).
