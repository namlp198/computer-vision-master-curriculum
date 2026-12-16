<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M10 — CUDA, GPU & Edge AI

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [10.1](lessons/10.1-gpu-fundamentals.md) | GPU Fundamentals | khung |
| [10.2](lessons/10.2-performance-optimization.md) | Performance Optimization | khung |
| [10.3](lessons/10.3-model-optimization.md) | Model Optimization | khung |
| [10.4](lessons/10.4-camera-to-gpu-pipeline-tren-jetson.md) | Camera-to-GPU Pipeline trên Jetson | khung |
| [10.5](lessons/10.5-edge-deployment.md) | Edge Deployment | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-10-01](labs/LAB-10-01.md) | Viết một CUDA kernel tiền xử lý (resize + normalize) và so sánh với OpenCV CPU. | khung |
| [LAB-10-02](labs/LAB-10-02.md) | Export một model PyTorch sang ONNX, build TensorRT engine. | khung |
| [LAB-10-03](labs/LAB-10-03.md) | So sánh FP32/FP16/INT8 về accuracy và latency. | khung |
| [LAB-10-04](labs/LAB-10-04.md) | Đo latency, FPS, RAM/VRAM và công suất trên Jetson ở các power mode. | khung |
| [LAB-10-05](labs/LAB-10-05.md) | Xây dựng pipeline camera → GPU → inference không copy về CPU. | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Hiểu cách khai thác GPU, tối ưu inference và xây dựng đường ống camera-to-inference hiệu quả trên thiết bị biên.

**Tầng:** Core · **Thời lượng:** ~100 giờ · **Cấp độ:** L4 · **Tiên quyết:** M04, M05, T1.2

## 10.1. GPU Fundamentals
- CPU vs GPU architecture; parallel computing.
- CUDA execution model: thread, block, grid, warp.
- Memory hierarchy: global, shared, register; coalescing.
- Host/device memory, pinned memory, unified memory.
- Kernel launch, streams, synchronization.

## 10.2. Performance Optimization
- Profiling với Nsight Systems/Nsight Compute.
- Memory bandwidth vs compute utilization (roofline).
- Data transfer overhead.
- Batching, pipeline parallelism.
- Kernel fusion concepts.
- Precision trade-offs.

## 10.3. Model Optimization
- ONNX export; operator compatibility.
- TensorRT engine building.
- FP32, FP16, INT8; post-training quantization và calibration dataset.
- Quantization-aware training (→ lý thuyết §4.4).
- Pruning và distillation.
- Dynamic shapes.
- Accuracy/performance trade-off.

## 10.4. Camera-to-GPU Pipeline trên Jetson
- V4L2 và camera driver trên Linux.
- Argus/libargus cho camera MIPI CSI.
- GStreamer pipeline; DeepStream cho multi-stream.
- VPI cho tiền xử lý tăng tốc (remap, resize, stereo disparity).
- NVMM/zero-copy buffer (→ áp dụng §11.2).
- [E] Isaac ROS và NITROS (truyền dữ liệu GPU giữa các ROS 2 node).

## 10.5. Edge Deployment
- NVIDIA Jetson platform; power modes (nvpmodel), jetson_clocks.
- Thermal throttling.
- Memory constraints (bộ nhớ dùng chung CPU/GPU).
- Multi-model scheduling (GPU, DLA).
- Container deployment.
- Device monitoring (tegrastats, jtop).
- OTA/update considerations.

**Thực hành bắt buộc**
- Viết một CUDA kernel tiền xử lý (resize + normalize) và so sánh với OpenCV CPU.
- Export một model PyTorch sang ONNX, build TensorRT engine.
- So sánh FP32/FP16/INT8 về accuracy và latency.
- Đo latency, FPS, RAM/VRAM và công suất trên Jetson ở các power mode.
- Xây dựng pipeline camera → GPU → inference không copy về CPU.

**Deliverable:** Edge AI Deployment Report với benchmark có thể tái lập (script + Docker image).

**Exit criteria**
- [ ] FP16 giảm mAP < 1% (tuyệt đối); INT8 giảm < 2% so với FP32, hoặc có phân tích nguyên nhân và cách khắc phục.
- [ ] Benchmark chạy lại cho latency lệch ≤ 5% (cùng power mode, cùng nhiệt độ ổn định).
- [ ] Pipeline camera → inference zero-copy giảm latency hoặc CPU so với pipeline thường, có số liệu.
- [ ] Báo cáo có bảng latency/FPS/công suất theo từng power mode và ghi nhận throttling khi chạy 30 phút.

**Tài liệu tham khảo**
- Hwu, Kirk, El Hajj – *Programming Massively Parallel Processors*.
- NVIDIA – *CUDA C++ Programming Guide*, *CUDA C++ Best Practices Guide*.
- NVIDIA TensorRT documentation; Jetson Linux Developer Guide.
- Tài liệu DeepStream, VPI, Isaac ROS.
