<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M11 — Real-Time Vision Systems

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [11.1](lessons/11.1-real-time-fundamentals.md) | Real-Time Fundamentals | khung |
| [11.2](lessons/11.2-pipeline-architecture.md) | Pipeline Architecture | khung |
| [11.3](lessons/11.3-resource-management.md) | Resource Management | khung |
| [11.4](lessons/11.4-reliability.md) | Reliability | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-11-01](labs/LAB-11-01.md) | Thiết kế pipeline đa luồng có latency budget cho từng tầng. | khung |
| [LAB-11-02](labs/LAB-11-02.md) | Đo latency percentile (p50/p95/p99) và jitter. | khung |
| [LAB-11-03](labs/LAB-11-03.md) | Thử tải nhiều camera/model. | khung |
| [LAB-11-04](labs/LAB-11-04.md) | Fault injection: rút camera, inference timeout, kill node. | khung |
| [LAB-11-05](labs/LAB-11-05.md) | Kiểm tra chạy liên tục nhiều giờ. | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Thiết kế hệ thống perception đáp ứng deadline và hoạt động ổn định trong thời gian dài.

**Tầng:** Core · **Thời lượng:** ~70 giờ · **Cấp độ:** L4 · **Tiên quyết:** M06, M10

## 11.1. Real-Time Fundamentals
- Latency vs throughput; FPS và frame interval.
- End-to-end latency và latency budget.
- Worst-case execution time concepts.
- Deadline, jitter.
- Queueing và backpressure.
- [E] Linux real-time: PREEMPT_RT, CPU isolation, scheduling policy.

## 11.2. Pipeline Architecture
- Producer-consumer; thread pool.
- Async processing.
- Double/triple buffering.
- Zero-copy (dạy chính ở đây).
- Frame dropping policy (giữ khung mới nhất hay xử lý hết).
- Timestamp propagation.
- Synchronization.

## 11.3. Resource Management
- CPU, GPU utilization; memory bandwidth.
- RAM/VRAM.
- Thermal constraints, power budget.
- Process priority.
- Watchdog và recovery.

## 11.4. Reliability
- Camera disconnect, frame corruption.
- Inference timeout, GPU error.
- Memory leak, node crash.
- Sensor timestamp drift.
- Recovery strategy; safe degradation.

**Thực hành bắt buộc**
- Thiết kế pipeline đa luồng có latency budget cho từng tầng.
- Đo latency percentile (p50/p95/p99) và jitter.
- Thử tải nhiều camera/model.
- Fault injection: rút camera, inference timeout, kill node.
- Kiểm tra chạy liên tục nhiều giờ.

**Deliverable:** Real-Time Vision System có báo cáo latency, resource và reliability.

**Exit criteria**
- [ ] Chạy liên tục ≥ 8 giờ: không crash, RSS tăng < 1%/giờ sau giai đoạn khởi động.
- [ ] p99 latency nằm trong budget đã khai báo; tỉ lệ khung bị bỏ được báo cáo.
- [ ] Mất camera được phát hiện < 1 s và phục hồi tự động < 5 s khi camera trở lại.
- [ ] Mỗi lỗi được fault-inject đều dẫn tới trạng thái đã định nghĩa (degrade/stop), có log.

**Tài liệu tham khảo**
- B. Gregg – *Systems Performance*.
- ROS 2 real-time working group documentation; ros2_tracing.
- Linux PREEMPT_RT documentation.
