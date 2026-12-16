# COMPUTER VISION MASTER CURRICULUM
## Chương trình đào tạo Computer Vision chuyên sâu cho Robotics, Autonomous Vehicles và Humanoid

- **Phiên bản:** 1.2
- **Ngày:** 16/12/2026
- **Thời lượng định hướng:**
  - **Lộ trình Core (L1 → L4):** ~1.400 giờ ≈ 16–18 tháng với 18–20 giờ/tuần.
  - **Chuyên sâu (Elective + Capstone B/C):** thêm ~290–340 giờ ≈ 3–4 tháng.
- **Định hướng:** Nắm vững nền tảng toán học, xử lý ảnh, học máy, thị giác 2D/3D, ước lượng trạng thái; thiết kế, triển khai và vận hành hệ thống perception thời gian thực trên robot và edge devices.
- **Ngôn ngữ và nền tảng chính:** Python, C++17/20, Ubuntu, OpenCV, PyTorch, CUDA, Open3D/PCL, Eigen/Sophus, Ceres/GTSAM, ROS 2, NVIDIA Jetson.

> **Thay đổi chính so với v1.0** (chi tiết ở Phụ lục A):
> 1. Sắp xếp lại module theo **đúng thứ tự học**, sửa các mâu thuẫn giữa lộ trình và thứ tự ưu tiên.
> 2. Software Engineering, Data & Research, Testing & Validation trở thành **3 luồng xuyên suốt** thay vì dồn về cuối.
> 3. Mỗi module có **số giờ, tầng (Core/Elective/Awareness), điều kiện tiên quyết, exit criteria đo được và tài liệu tham khảo**.
> 4. **Gộp nội dung trùng lặp**: mỗi chủ đề chỉ dạy một lần, nơi khác ghi "áp dụng §x.y".
> 5. Bổ sung: **State Estimation & Sensor Fusion (có GNSS/RTK)**, **Simulation & Synthetic Data**, phương pháp **learned 3D/geometry**, **camera pipeline trên Jetson**, **tiêu chuẩn an toàn**.

---

# 1. Mục tiêu đào tạo

Chương trình hướng tới năng lực tự thiết kế và làm chủ một hệ thống Computer Vision hoàn chỉnh, không chỉ dừng ở việc huấn luyện một model AI.

Sau khi hoàn thành, người học cần có khả năng:

1. Hiểu bản chất toán học và vật lý của quá trình hình thành ảnh.
2. Xử lý ảnh số, phân tích chất lượng ảnh và xây dựng pipeline tiền xử lý.
3. Hiểu camera, image sensor, optics, exposure, ISP, calibration và các giao tiếp truyền dữ liệu.
4. Huấn luyện, đánh giá và tối ưu các mô hình deep learning cho perception.
5. Xây dựng các hệ thống 2D vision: classification, detection, segmentation, tracking, OCR.
6. Làm việc với depth, stereo, point cloud và 3D geometry.
7. Ước lượng trạng thái và tích hợp camera với LiDAR, IMU, wheel odometry, GNSS/RTK (VO/VIO/SLAM, EKF, factor graph).
8. Xây dựng perception pipeline cho robot di động, xe tự hành và humanoid.
9. Triển khai inference thời gian thực trên GPU/edge computer.
10. Thiết kế hệ thống có thể kiểm thử, đo lường, debug, bảo trì và đưa vào sản phẩm thương mại.

## 1.1. Năng lực đầu ra

| Cấp độ | Năng lực | Đạt được sau |
|---|---|---|
| L1 – Foundation | Hiểu ảnh số, toán học, OpenCV và quy trình xử lý ảnh cơ bản | Phase 1 |
| L2 – Practitioner | Xây dựng được pipeline CV/AI 2D và đánh giá mô hình | Phase 2 |
| L3 – Advanced | Làm chủ 3D vision, calibration, state estimation, sensor fusion và perception cho robot | Phase 3 |
| L4 – System Engineer | Thiết kế hệ thống perception real-time, tối ưu và triển khai trên edge | Phase 4 + Capstone A |
| L5 – Architect/Research Engineer | Thiết kế kiến trúc perception phức tạp, đánh giá công nghệ mới và dẫn dắt R&D | Phase 5 + kinh nghiệm thực tế |

> L5 không thể đạt chỉ bằng một chương trình học; cần thêm thời gian dẫn dắt dự án thật. Chương trình chỉ cung cấp nền tảng để tiến tới L5.

---

# 2. Triết lý và cấu trúc chương trình

Không học Computer Vision theo kiểu chỉ chạy theo model hoặc framework. Chương trình gồm bốn lớp:

1. **Core Foundation:** Toán học, xử lý ảnh, camera và nền tảng ML/DL.
2. **Perception Specialization:** 2D CV, 3D CV, state estimation, spatial intelligence và các lĩnh vực ứng dụng.
3. **System Engineering:** ROS 2, GPU, real-time, deployment — cộng với 3 luồng xuyên suốt về phần mềm, dữ liệu và kiểm định.
4. **Capstone Projects:** Xây dựng sản phẩm tích hợp, đo được hiệu năng và độ tin cậy.

Mỗi chủ đề đi qua chu trình **Theory → Implementation → Experiment → Measurement → Engineering Review**.

Không chỉ ghi nhận model chạy được. Cần đo accuracy, latency, throughput, memory, robustness, failure cases và khả năng tái lập kết quả.

## 2.1. Phân tầng nội dung

Mỗi module và mỗi mục nội dung được gắn một trong ba tầng:

| Tầng | Ý nghĩa | Mức độ yêu cầu |
|---|---|---|
| **Core [C]** | Bắt buộc cho lộ trình L1–L4 | Hiểu lý thuyết + tự cài đặt + đo lường + qua exit criteria |
| **Elective [E]** | Chọn theo hướng chuyên sâu | Học khi cần cho dự án hoặc hướng đi đã chọn |
| **Awareness [A]** | Chỉ cần biết khái niệm | Đọc tổng quan, biết khi nào cần dùng, không bắt buộc cài đặt |

Trong một module Core, mục không gắn nhãn được hiểu là **[C]**.

## 2.2. Ba luồng xuyên suốt

Ba năng lực sau **không học dồn vào cuối** mà được rèn liên tục từ tháng đầu tiên. Mỗi phase có một mốc (milestone) cụ thể cho từng luồng (xem Mục 5).

| Luồng | Nội dung | Thay cho (v1.0) |
|---|---|---|
| **T1 – Software Engineering & Quality** | Repo, Git, tests, CMake, packaging, CI, C++ production | Module 11 |
| **T2 – Data & Research Engineering** | Dataset, annotation, versioning, experiment tracking, đọc và tái lập paper | Module 16 |
| **T3 – Testing, Validation & Safety** | Metrics, test plan, regression, field validation, FMEA, tiêu chuẩn an toàn | Module 15 |

## 2.3. Cấu trúc chuẩn của mỗi module

Mỗi module trong tài liệu có cùng khung:

1. **Mục tiêu**
2. **Tầng · Thời lượng · Cấp độ · Tiên quyết**
3. **Nội dung** (gắn nhãn [C]/[E]/[A]; chủ đề đã dạy ở nơi khác ghi "→ áp dụng §x.y")
4. **Thực hành bắt buộc**
5. **Deliverable**
6. **Exit criteria** — điều kiện đo được để xem module là hoàn thành
7. **Tài liệu tham khảo**

> **Về ngưỡng trong exit criteria:** các con số là **mức gợi ý** cho phần cứng và dữ liệu phổ thông. Khi điều chỉnh theo phần cứng thực tế, phải ghi rõ lý do trong báo cáo, không hạ ngưỡng chỉ để "qua".

## 2.4. Liên kết với các chương trình khác

Nếu người học đồng thời theo các chương trình liên quan (ví dụ chương trình chuyên sâu về SLAM/Nav2 hoặc về Embedded Systems), các phần trùng nên **tham chiếu chéo thay vì học lại**:

| Chủ đề trong chương trình này | Có thể tham chiếu sang |
|---|---|
| M06 ROS 2, M08 SLAM/localization, M09 Nav2 integration | Chương trình SLAM/Nav2 |
| M03 camera interfaces, M10 V4L2/driver, đồng bộ phần cứng (trigger, PPS) | Chương trình Embedded Systems |

Chương trình này tập trung vào **phần thị giác** của các chủ đề đó: camera model, visual features, visual-inertial, fusion với camera.

---

# 3. Kiến thức nền tảng và môi trường phát triển

## 3.1. Ngôn ngữ lập trình

### Python
- Cú pháp, kiểu dữ liệu, cấu trúc dữ liệu, OOP, type hints.
- NumPy, SciPy, Matplotlib.
- OpenCV Python.
- PyTorch và torchvision.
- Data pipeline, multiprocessing, profiling (cProfile, py-spy).
- Quản lý môi trường bằng `venv`/Conda/uv và dependency bằng pip.

### C++
- C++17/20, STL, templates, smart pointers.
- Memory management, RAII, move semantics.
- Multithreading, mutex, condition variable, atomic.
- CMake, compiler, linker, shared library.
- Eigen; Python/C++ interoperability (pybind11) khi cần.
- Debugging với GDB và profiling.

**Định hướng:** Python phục vụ nghiên cứu, thử nghiệm và training; C++ phục vụ các thành phần cần hiệu năng, tích hợp hệ thống và triển khai production.

> Phần nâng cao về C++ production (ABI, lock contention, SIMD, zero-copy) nằm trong **luồng T1**, giai đoạn T1.3.

## 3.2. Hệ điều hành và công cụ

- Ubuntu Linux: filesystem, process, thread, permission, systemd service, log.
- Shell scripting, SSH, Git và Git workflow.
- Docker và container (kể cả container cho Jetson).
- CMake, Ninja, GCC/Clang.
- GDB, Valgrind, AddressSanitizer/ThreadSanitizer.
- Benchmark và profiling (perf, Nsight Systems).
- Jupyter Notebook cho nghiên cứu; codebase/package rõ ràng cho sản phẩm.

### Phiên bản stack chuẩn

| Thành phần | Phiên bản |
|---|---|
| Hệ điều hành | Ubuntu 24.04 LTS (PC, WSL2 và Jetson) |
| ROS 2 | Jazzy Jalisco (LTS) |
| Python | 3.12 |
| Jetson Orin | JetPack 7.2.x (L4T 39.2.x) |

> Đối chiếu ma trận hỗ trợ của NVIDIA (module Orin, camera driver, VPI, DeepStream, Isaac ROS) trước khi mua phần cứng và khi bắt đầu Phase 4. Nếu driver camera bắt buộc JetPack 6 (Ubuntu 22.04), ghi rõ ngoại lệ trong báo cáo.

## 3.3. Bộ công cụ chính

| Nhóm | Công cụ |
|---|---|
| Image processing | OpenCV, NumPy, SciPy |
| Deep learning | PyTorch, torchvision |
| Geometry/3D | Open3D, PCL, Eigen, Sophus |
| Optimization/Estimation | Ceres Solver, GTSAM (hoặc g2o), evo (đánh giá quỹ đạo) |
| Calibration | OpenCV calib, Kalibr, các công cụ calibration camera–LiDAR |
| GPU | CUDA, cuDNN, TensorRT, VPI |
| Camera pipeline | V4L2, GStreamer, DeepStream, Argus (Jetson) |
| Robotics | ROS 2, tf2, image_transport, message_filters, Nav2, Isaac ROS |
| Simulation | Gazebo, Isaac Sim, CARLA |
| Visualization | RViz2, Foxglove, Open3D visualizer, Rerun |
| Data | CVAT, Label Studio, FiftyOne, DVC |
| Experiment tracking | MLflow hoặc Weights & Biases |
| Build/deploy | CMake, Docker, Git, ONNX Runtime |
| Evaluation | pytest, GoogleTest, Google Benchmark, ros2_tracing |

---

# 4. Curriculum chi tiết – 15 Modules + 3 luồng xuyên suốt

## 4.0. Tổng quan

Thứ tự module dưới đây **chính là thứ tự học**.

| # | Module | Tầng | Giờ | Cấp độ | Tiên quyết | Phase |
|---|---|---|---:|---|---|---|
| M01 | Mathematics for Computer Vision | C | 80 | L1 | — | 1 |
| M02 | Digital Image Processing | C | 60 | L1 | M01 (một phần) | 1 |
| M03 | Camera & Imaging System Engineering | C | 80 | L1–L3 | M01, M02 | 1 |
| M04 | Machine Learning & Deep Learning | C | 110 | L2 | M01 | 2 |
| M05 | 2D Computer Vision & AI Perception | C | 120 | L2 | M02, M04 | 2 |
| M06 | ROS 2 for Perception | C | 50 | L2–L3 | T1.1 | 3 |
| M07 | 3D Computer Vision | C | 120 | L3 | M01, M03, M06 | 3 |
| M08 | State Estimation, Localization & Sensor Fusion | C | 130 | L3 | M01, M07 | 3 |
| M09 | Robotics Computer Vision | C | 90 | L3 | M05, M07, M08 | 3 |
| M10 | CUDA, GPU & Edge AI | C | 100 | L4 | M04, M05, T1.2 | 4 |
| M11 | Real-Time Vision Systems | C | 70 | L4 | M06, M10 | 4 |
| M12 | Advanced AI Perception & Spatial Intelligence | E | 60 | L4–L5 | M05, M07 | 5 |
| M13 | Simulation & Synthetic Data | E (khuyến nghị) | 50 | L3–L4 | M05, M06 | 5 |
| M14 | Autonomous Vehicle Computer Vision | E | 80 | L4–L5 | M07, M08, M10 | 5 |
| M15 | Humanoid Computer Vision | E | 80 | L4–L5 | M07, M09, M12 | 5 |
| T1 | Software Engineering & Quality | C | 120 | L1–L4 | — | 1–4 |
| T2 | Data & Research Engineering | C | 60 | L2–L5 | — | 2–5 |
| T3 | Testing, Validation & Safety | C | 70 | L2–L4 | — | 2–4 |

**Tổng Core** (M01–M11 + T1–T3): ~1.260 giờ. Cộng Capstone A (~150 giờ) ≈ **1.410 giờ**.
**Chuyên sâu:** M12 + M13 + một trong M14/M15 (~190 giờ) + Capstone B hoặc C (~100–150 giờ).

## 4.1. Nguyên tắc "dạy một lần"

| Chủ đề | Dạy chính tại | Áp dụng tại |
|---|---|---|
| Homogeneous coordinates | §1.1 | §1.4, M03, M07 |
| Kalman filter (KF/EKF/UKF) | §8.1 | §5.4 tracking, §14.4 |
| Robust estimation (RANSAC, M-estimator) | §1.2 | §2.5, §7.3, §8.4 |
| Bayer pattern / CFA | §3.1 | §2.1, §3.5 |
| Camera calibration (intrinsic, stereo, hand-eye) | §3.4 | §7.2, §9.5, §15.2 |
| Calibration & đồng bộ camera–LiDAR–IMU | §8.5 | §9.1, §14.3 |
| VO/VIO/Visual SLAM | §8.3 | §9.2, §15.5 |
| ROS 2, tf2, QoS, message_filters | M06 | M07, M08, M09, M11 |
| Zero-copy, buffering | §11.2 | §10.4, T1.3 |

---

# MODULE 01 – Mathematics for Computer Vision

**Mục tiêu:** Hiểu các phép toán và mô hình toán học đứng sau xử lý ảnh, camera geometry, optimization, 3D vision, state estimation và machine learning.

**Tầng:** Core · **Thời lượng:** ~80 giờ · **Cấp độ:** L1 · **Tiên quyết:** đại số và giải tích phổ thông

## 1.1. Linear Algebra
- Scalar, vector, matrix, tensor.
- Matrix multiplication, transpose, inverse, determinant, rank.
- Eigenvalues và eigenvectors.
- Singular Value Decomposition (SVD).
- Orthogonal matrix, rotation matrix.
- Coordinate transformation.
- Homogeneous coordinates (dạy chính ở đây).
- Least-squares, normal equations, pseudo-inverse; QR và Cholesky.
- Điều kiện số (condition number) và ổn định số học.

## 1.2. Calculus, Optimization và Robust Estimation
- Derivative, partial derivative, gradient, chain rule.
- Jacobian và Hessian; kiểm tra Jacobian bằng sai phân hữu hạn.
- Gradient descent, stochastic gradient descent.
- Loss function và optimization landscape.
- Gauss-Newton, Levenberg–Marquardt.
- Nonlinear least-squares; sparse structure.
- **Robust estimation:** outlier, RANSAC tổng quát, M-estimator (Huber, Cauchy, Tukey), robust kernel trong bundle adjustment.
- Ceres Solver ở mức sử dụng.

## 1.3. Probability và Statistics
- Probability distributions; Gaussian/Normal distribution, Gaussian nhiều chiều.
- Mean, variance, covariance; correlation.
- Conditional probability và Bayes' theorem.
- Maximum Likelihood Estimation (MLE) và Maximum a Posteriori (MAP).
- Noise models và uncertainty propagation (tuyến tính hoá, Monte Carlo).
- Chi-square test, Mahalanobis distance.

> Kalman filter: → dạy chính tại §8.1.

## 1.4. Geometry
- 2D/3D coordinate systems; Euclidean geometry.
- Projective geometry; điểm và đường ở vô cực.
- 2D/3D transformations: rigid, similarity, affine, projective (homography).
- Perspective projection.
- Epipolar geometry, essential/fundamental matrix.
- Triangulation.

## 1.5. 3D Rotation và Pose
- SO(3), SE(3).
- Euler angles và gimbal lock.
- Rotation matrix, axis-angle, quaternion; chuyển đổi qua lại.
- Rigid-body transformation; pose composition và inverse transform.
- Lie algebra so(3), se(3) ở mức ứng dụng: exp/log map, perturbation, Jacobian trên manifold.
- Nội suy pose (SLERP).
- Sophus ở mức sử dụng.

**Thực hành bắt buộc**
- Viết thư viện chuyển đổi tọa độ 2D/3D và biểu diễn rotation (NumPy + Eigen/Sophus).
- Cài đặt phép biến đổi rigid-body, compose/inverse SE(3).
- Tự giải least-squares tuyến tính và Levenberg–Marquardt cho bài toán fitting có nhiễu.
- Cài RANSAC fitting đường thẳng/mặt phẳng; so sánh với least-squares khi có 30% outlier.
- Mô phỏng camera projection từ điểm 3D sang ảnh 2D.

**Deliverable:** Thư viện toán học nhỏ cho CV/robotics (Python + C++), có unit tests và notebook minh hoạ.

**Exit criteria**
- [ ] Test coverage ≥ 90% cho thư viện.
- [ ] `T * T⁻¹` khác ma trận đơn vị < 1e-9; chuyển đổi quaternion ↔ rotation matrix ↔ axis-angle khứ hồi khớp < 1e-9.
- [ ] Hàm projection cho kết quả khớp `cv2.projectPoints` < 1e-6 px.
- [ ] Jacobian giải tích khớp sai phân hữu hạn (sai số tương đối < 1e-5).
- [ ] LM phục hồi tham số trên dữ liệu tổng hợp nằm trong khoảng 3σ; RANSAC phục hồi mô hình đúng khi có 30% outlier.
- [ ] Giải thích được bằng lời: vì sao dùng quaternion thay Euler, vì sao cần robust kernel.

**Tài liệu tham khảo**
- G. Strang – *Introduction to Linear Algebra*.
- Deisenroth, Faisal, Ong – *Mathematics for Machine Learning*.
- Nocedal & Wright – *Numerical Optimization* (chương least-squares).
- J. Solà et al. – *A micro Lie theory for state estimation in robotics* (2018).
- T. Barfoot – *State Estimation for Robotics* (phần hình học 3D).

---

# MODULE 02 – Digital Image Processing

**Mục tiêu:** Hiểu ảnh số từ mức pixel đến các phép biến đổi và xử lý ảnh truyền thống.

**Tầng:** Core · **Thời lượng:** ~60 giờ · **Cấp độ:** L1 · **Tiên quyết:** M01 §1.1

## 2.1. Image Fundamentals
- Pixel, resolution, aspect ratio.
- Grayscale, RGB, BGR, HSV, Lab.
- Bit depth: 8-bit, 10-bit, 12-bit, 16-bit.
- Dynamic range.
- Quantization và sampling; aliasing.
- Image histogram.
- Gamma và linear intensity.
- Ảnh raw: → áp dụng Bayer/CFA từ §3.1.

## 2.2. Spatial Filtering
- Convolution và correlation.
- Kernel/filter; separable filter.
- Gaussian blur, median filter, bilateral filter.
- Sharpening.
- Edge detection: Sobel, Scharr, Laplacian, Canny.
- Image pyramid (Gaussian, Laplacian).

## 2.3. Frequency Domain
- Fourier Transform, Discrete Fourier Transform, frequency spectrum.
- Low-pass/high-pass filter.
- Noise và periodic artifacts.
- [A] Wavelet.

## 2.4. Morphology
- Erosion, dilation, opening, closing.
- Morphological gradient, top-hat, black-hat.
- Structuring element.

## 2.5. Segmentation và Feature Extraction truyền thống
- Thresholding, Otsu, adaptive thresholding.
- Connected components, contours.
- Hough transform.
- Corner detection (Harris, Shi-Tomasi, FAST).
- Feature descriptors: ORB, SIFT; matching, ratio test.
- Homography estimation với RANSAC (→ áp dụng §1.2).

## 2.6. Image Quality
- Blur/sharpness, contrast, noise, saturation, exposure.
- SNR và dynamic range.
- PSNR, SSIM và giới hạn của chúng; [A] chỉ số cảm nhận (LPIPS).

**Thực hành bắt buộc**
- Xây dựng chương trình đánh giá chất lượng ảnh.
- Phát hiện ảnh mờ, thiếu sáng, cháy sáng và tương phản thấp.
- Xây dựng pipeline tiền xử lý ảnh cho OCR hoặc inspection.
- So sánh ảnh 8-bit và 12-bit trong một tình huống thực tế (vùng tối, vùng sáng gắt).
- Ghép ảnh panorama hai ảnh bằng ORB + homography.

**Deliverable:** Image Processing Toolkit có báo cáo chất lượng ảnh.

**Exit criteria**
- [ ] Bộ phát hiện ảnh mờ/thiếu sáng/cháy sáng đạt F1 ≥ 0.90 trên tập ≥ 200 ảnh tự gán nhãn.
- [ ] Báo cáo so sánh 8-bit và 12-bit có số liệu (SNR vùng tối, số pixel bão hoà).
- [ ] Pipeline tiền xử lý cải thiện chỉ số đích (ví dụ độ chính xác OCR) so với ảnh gốc, có bảng so sánh.
- [ ] Giải thích được khi nào PSNR/SSIM cho kết luận sai.

**Tài liệu tham khảo**
- Gonzalez & Woods – *Digital Image Processing*.
- R. Szeliski – *Computer Vision: Algorithms and Applications* (2nd ed.), chương 3, 7.
- OpenCV documentation – tutorials Image Processing và Feature Detection.

---

# MODULE 03 – Camera & Imaging System Engineering

**Mục tiêu:** Làm chủ cách camera tạo ra dữ liệu ảnh và hiểu các thành phần phần cứng ảnh hưởng đến chất lượng perception.

**Tầng:** Core · **Thời lượng:** ~80 giờ · **Cấp độ:** L1–L3 · **Tiên quyết:** M01, M02

## 3.1. Image Sensor
- CMOS image sensor fundamentals.
- Pixel architecture và pixel size.
- Rolling shutter và global shutter; rolling-shutter distortion khi chuyển động.
- Color filter array và Bayer pattern (dạy chính ở đây).
- Quantum efficiency, full-well capacity.
- Read noise, dark current, shot noise.
- Dynamic range.
- Exposure time, gain, frame rate.
- Mono và color sensor.
- [A] NIR, SWIR, thermal, event camera – phạm vi và ứng dụng.

## 3.2. Optics
- Focal length, Field of View (FOV).
- Aperture/F-number, Depth of Field.
- Focus và focus distance.
- Distortion, vignetting.
- Lens mount và back focal distance.
- Lens/sensor matching (image circle, độ phân giải quang học).
- Motion blur: quan hệ exposure time – tốc độ – khoảng cách.

## 3.3. Camera Interfaces
- USB2/USB3, UVC, USB3 Vision.
- GigE Vision.
- MIPI CSI-2.
- [A] Camera Link, CoaXPress.
- [A] GMSL/FPD-Link ở mức kiến trúc.
- Bandwidth calculation.
- Trigger, strobe và synchronization.
- Power, grounding, cable và EMC/EMI considerations.

## 3.4. Camera Calibration
- Intrinsic, extrinsic parameters; distortion coefficients.
- Pinhole camera model; fisheye/omnidirectional model.
- Checkerboard/ChArUco calibration; thiết kế bộ ảnh calibration tốt (độ phủ, góc nghiêng).
- Stereo calibration.
- Hand-eye calibration (AX = XB).
- Calibration validation: reprojection error, held-out set, độ không chắc chắn của tham số.
- Theo dõi calibration theo thời gian (drift do nhiệt, rung).

> Calibration camera–LiDAR–IMU: → dạy chính tại §8.5.

## 3.5. ISP – Image Signal Processing
- Black-level correction.
- Demosaicing.
- White balance.
- Denoising.
- Color correction.
- Gamma/tone mapping.
- Sharpening.
- HDR concepts.
- ISP tuning và ảnh hưởng của ISP tới AI perception (train trên ảnh một ISP, chạy trên ISP khác).

## 3.6. Camera System Design
- Chọn sensor theo use case.
- Chọn lens và FOV.
- Exposure strategy (auto/manual, giới hạn exposure theo motion blur).
- Frame rate và bandwidth.
- Thermal management.
- Mechanical mounting và vibration.
- Lighting design.
- Trigger/synchronization.
- Reliability và environmental considerations (IP rating, nhiệt độ, sương, bụi).

**Thực hành bắt buộc**
- Calibrate một camera công nghiệp (và một stereo pair nếu có).
- Đo FOV thực tế và so sánh với tính toán.
- Đánh giá ảnh hưởng exposure/gain/lighting tới detection (dùng detector pretrained có sẵn, chỉ chạy inference; lý thuyết và huấn luyện học ở §5.2).
- Xây dựng camera acquisition pipeline có điều khiển exposure/gain.
- Đo bandwidth và latency glass-to-host của đường truyền camera (ví dụ chụp đồng hồ/LED nhấp nháy).

**Deliverable:** Camera Engineering Report cho một hệ thống camera cụ thể (từ yêu cầu → chọn sensor/lens → đo kiểm).

**Exit criteria**
- [ ] Reprojection error RMS < 0.3 px trên tập calibration; < 0.5 px trên tập ảnh kiểm chứng độc lập.
- [ ] FOV đo được lệch so với tính toán ≤ 3%.
- [ ] Bandwidth tính toán lệch so với đo thực ≤ 10%.
- [ ] Có số đo latency glass-to-host (p50/p95) và giải thích các thành phần.
- [ ] Báo cáo có ít nhất một thí nghiệm định lượng ảnh hưởng của exposure/gain tới chỉ số detection.

**Tài liệu tham khảo**
- R. Hartley & A. Zisserman – *Multiple View Geometry in Computer Vision*, chương 6–7.
- Z. Zhang – *A flexible new technique for camera calibration* (2000).
- J. Nakamura (ed.) – *Image Sensors and Signal Processing for Digital Still Cameras*.
- EMVA 1288 – tiêu chuẩn đặc tính camera/sensor.
- Tài liệu GigE Vision/USB3 Vision và datasheet sensor của nhà sản xuất.

---

# MODULE 04 – Machine Learning & Deep Learning

**Mục tiêu:** Hiểu nền tảng ML/DL để có thể lựa chọn, huấn luyện, đánh giá và debug mô hình.

**Tầng:** Core · **Thời lượng:** ~110 giờ · **Cấp độ:** L2 · **Tiên quyết:** M01

## 4.1. Machine Learning Fundamentals
- Supervised, unsupervised và self-supervised learning.
- Classification và regression.
- Train/validation/test split.
- Overfitting và underfitting; bias-variance trade-off.
- Feature engineering.
- Data leakage.
- Cross-validation.
- Metrics và class imbalance.

## 4.2. Neural Network
- Perceptron và multilayer perceptron.
- Activation functions.
- Forward propagation, backpropagation (tự cài đặt một lần).
- Loss functions.
- Optimizers: SGD, Adam, AdamW.
- Learning rate scheduling, warmup.
- Weight initialization.
- Regularization, dropout, batch/layer normalization.
- Mixed precision training.

## 4.3. CNN
- Convolution layer; padding, stride, dilation.
- Pooling.
- Receptive field, feature maps.
- Residual connection.
- Depthwise separable convolution.
- Feature pyramid.

## 4.4. Modern Deep Learning
- Attention mechanism, self-attention.
- Transformer, Vision Transformer.
- Positional encoding.
- Encoder/decoder.
- Transfer learning, fine-tuning; [E] parameter-efficient fine-tuning (LoRA, adapter).
- Distillation.
- Self-supervised learning (contrastive, masked image modeling); backbone tự giám sát kiểu DINOv2.
- [A] Quantization-aware training (→ thực hành tại §10.3).

## 4.5. Training Engineering
- Dataset organization, annotation quality.
- Data augmentation.
- Reproducibility (seed, deterministic ops, phiên bản thư viện).
- Checkpointing.
- Hyperparameter tuning.
- Error analysis.
- Debug training: loss không giảm, NaN, overfit một batch nhỏ.

> Experiment tracking, dataset versioning, model registry: → luồng T2.

**Thực hành bắt buộc**
- Tự cài backpropagation cho MLP nhỏ bằng NumPy, so sánh gradient với PyTorch.
- Train một image classifier từ đầu.
- Fine-tune một pretrained model.
- So sánh augmentation và optimizer.
- Phân tích lỗi theo class và theo điều kiện ảnh.
- Lưu lại đầy đủ cấu hình để tái lập training.

**Deliverable:** Training repository có config, dataset manifest, logs, checkpoints và evaluation report.

**Exit criteria**
- [ ] Gradient tự cài khớp autograd (sai số tương đối < 1e-6).
- [ ] Classifier train từ đầu đạt ≥ 85% accuracy trên CIFAR-10 (hoặc mức tương đương trên dataset tự chọn, có baseline đối chiếu).
- [ ] Chạy lại training từ config cho kết quả lệch ≤ 0.5% accuracy.
- [ ] Báo cáo error analysis chỉ ra ít nhất 3 nhóm lỗi và đề xuất hành động cho từng nhóm.

**Tài liệu tham khảo**
- S. Prince – *Understanding Deep Learning* (2023).
- A. Zhang et al. – *Dive into Deep Learning*.
- Goodfellow, Bengio, Courville – *Deep Learning*.
- Stanford CS231n – Deep Learning for Computer Vision.
- A. Karpathy – *A Recipe for Training Neural Networks* (blog).

---

# MODULE 05 – 2D Computer Vision & AI Perception

**Mục tiêu:** Làm chủ các bài toán perception 2D thường gặp trong công nghiệp và robotics.

**Tầng:** Core · **Thời lượng:** ~120 giờ · **Cấp độ:** L2 · **Tiên quyết:** M02, M04

## 5.1. Image Classification
- Classification pipeline.
- CNN/ViT classifiers.
- Top-k accuracy, confusion matrix.
- Class imbalance.
- Open-set và out-of-distribution detection.

## 5.2. Object Detection
- Bounding box representation.
- Anchor-based và anchor-free.
- One-stage và two-stage detectors.
- YOLO family, Faster R-CNN, DETR family (RT-DETR).
- NMS và các biến thể.
- IoU, precision, recall, mAP (đọc đúng mAP@0.5 và mAP@0.5:0.95).
- Small-object detection.
- Detection under occlusion.

## 5.3. Image Segmentation
- Semantic, instance, panoptic segmentation.
- U-Net, DeepLab, Mask R-CNN.
- Transformer-based segmentation (Mask2Former).
- Dice, IoU, pixel accuracy.

## 5.4. Object Tracking
- Tracking-by-detection.
- Motion model với Kalman filter (→ áp dụng §8.1).
- Data association, Hungarian algorithm.
- SORT/DeepSORT/ByteTrack.
- ID switch, track lifecycle.
- MOT metrics: MOTA, IDF1, HOTA.

## 5.5. OCR và Document Vision
- Text detection, text recognition.
- CTC, attention-based recognition, Transformer OCR.
- Layout analysis.
- Perspective correction.
- Image quality và OCR confidence.
- Regex/business-rule validation.
- End-to-end OCR pipeline.

## 5.6. Industrial Vision
- Defect detection, anomaly detection (học chỉ với mẫu tốt).
- Surface inspection.
- Measurement (cần calibration → §3.4), counting, presence/absence.
- Lighting and fixture design (→ áp dụng §3.6).
- Rule-based + AI hybrid pipeline.

**Thực hành bắt buộc**
- Xây dựng object detection pipeline trên dataset tự thu thập.
- Xây dựng segmentation pipeline.
- Xây dựng multi-object tracking pipeline.
- Xây dựng OCR pipeline có bước validation.
- Thực hiện error analysis với dữ liệu thực tế.

**Deliverable:** 2D Perception SDK với API inference thống nhất (detect/segment/track/ocr), có tests.

**Exit criteria**
- [ ] Báo cáo detection có mAP@0.5:0.95, mAP@0.5, PR curve theo class, và khoảng tin cậy (bootstrap) trên tập test tách biệt.
- [ ] Detector tự train vượt baseline pretrained chưa fine-tune trên dữ liệu đích, có bảng so sánh.
- [ ] Tracker báo cáo HOTA và IDF1 trên một tập chuẩn (ví dụ tập con MOT17) và trên dữ liệu thực.
- [ ] Bước validation trong OCR giảm tỉ lệ lỗi đầu ra (có số liệu trước/sau).
- [ ] SDK có ít nhất 1 integration test cho mỗi tác vụ.

**Tài liệu tham khảo**
- Ren et al. – Faster R-CNN (2015); Redmon et al. – YOLO (2016); Carion et al. – DETR (2020).
- Ronneberger et al. – U-Net (2015); He et al. – Mask R-CNN (2017).
- Bewley et al. – SORT (2016); Zhang et al. – ByteTrack (2022); Luiten et al. – HOTA (2020).
- Shi et al. – CRNN (2015); Graves et al. – CTC (2006).
- Tài liệu MMDetection, Ultralytics, Detectron2.

---

# MODULE 06 – ROS 2 for Perception

**Mục tiêu:** Nắm ROS 2 đủ sâu để mọi module robotics phía sau được xây dựng trực tiếp trên ROS 2. Module này học **trước** 3D/Robotics để tránh tình trạng deliverable yêu cầu ROS 2 nhưng chưa học.

**Tầng:** Core · **Thời lượng:** ~50 giờ · **Cấp độ:** L2–L3 · **Tiên quyết:** T1.1, Python và C++ cơ bản

## 6.1. ROS 2 Fundamentals
- Nodes, topics, services, actions.
- Parameters, launch files.
- Executors, callback groups.
- QoS (reliability, durability, history, depth) và hệ quả với dữ liệu camera.
- Composition và intra-process communication.
- Lifecycle nodes.
- tf2: frames, static/dynamic transforms, lookup theo thời gian.

## 6.2. Sensor Interfaces
- sensor_msgs/Image, CameraInfo, PointCloud2, Imu, LaserScan, NavSatFix.
- image_transport, compressed image transport.
- Camera driver integration.
- Timestamp handling: header stamp, thời điểm chụp và thời điểm nhận.
- message_filters (exact/approximate time sync).

## 6.3. Perception Nodes
- Kiến trúc node: acquisition → preprocessing → inference → tracking → output.
- Message contracts (vision_msgs, custom messages).
- Diagnostics (diagnostic_updater).
- QoS selection cho từng loại topic.

## 6.4. Debugging và Tooling
- rosbag2 recording/replay.
- RViz2, Foxglove.
- Topic rate, latency, `ros2 topic hz/delay`.
- TF debugging (view_frames, tf2_echo).
- [E] ros2_tracing cho phân tích latency.

## 6.5. Gazebo nhập môn
- World, model, robot mô tả bằng URDF/SDF.
- Gắn camera, depth, LiDAR, IMU mô phỏng; bridge sang ROS 2 (ros_gz).
- Sim time (`use_sim_time`), ghi rosbag2 từ mô phỏng.
- Phạm vi: đủ để chạy M07–M09 và Capstone A v0; synthetic data và sim-to-real học ở M13.

**Thực hành bắt buộc**
- Viết ROS 2 camera subscriber và perception node bằng cả Python và C++.
- Publish detection (vision_msgs) và point cloud.
- Visualize trong RViz2/Foxglove.
- Replay rosbag và chạy regression test tự động trong CI.
- So sánh latency giữa node riêng lẻ và composable node (intra-process).
- Dựng robot có camera trong Gazebo, chạy perception node trên dữ liệu mô phỏng.

**Deliverable:** ROS 2 Perception Skeleton: package có launch, config, lifecycle, diagnostics và test — làm khung cho M07–M09 và Capstone A.

**Exit criteria**
- [ ] Node Python và C++ cùng chạy được với một launch file, tham số hoá qua YAML.
- [ ] Regression test replay rosbag chạy được trong CI, so sánh output với golden output.
- [ ] Có bảng latency từng topic (p50/p95) và giải thích lựa chọn QoS.
- [ ] Composable node giảm latency/CPU so với node riêng lẻ, có số liệu.

**Tài liệu tham khảo**
- ROS 2 documentation (bản LTS đang dùng); Nav2 documentation.
- F. M. Rico – *A Concise Introduction to Robot Programming with ROS2*.
- REP 103 (đơn vị và quy ước toạ độ), REP 105 (frames cho mobile robot).

---

# MODULE 07 – 3D Computer Vision

**Mục tiêu:** Hiểu và xử lý dữ liệu không gian 3D, nền tảng cho robot navigation, localization và manipulation.

**Tầng:** Core · **Thời lượng:** ~120 giờ · **Cấp độ:** L3 · **Tiên quyết:** M01, M03, M06

## 7.1. Depth Sensing
- Stereo, structured light, Time-of-Flight.
- Active IR và passive stereo.
- Depth noise và invalid depth.
- Depth-to-point-cloud conversion.
- Depth alignment (depth ↔ color).
- Range limitations và material effects (kính, bề mặt đen, phản xạ).

## 7.2. Stereo Vision
- Stereo geometry, epipolar constraint (→ áp dụng §1.4).
- Rectification (→ dùng stereo calibration §3.4).
- Disparity map, cost matching.
- Semi-global matching.
- Triangulation.
- Depth error theo khoảng cách: σ_Z ≈ Z²·σ_d / (f·B).
- **Learned stereo** và **monocular depth foundation model**: ưu/nhược so với SGM, chi phí tính toán, khả năng tổng quát hoá.

## 7.3. Point Cloud Processing
- Point cloud representation, coordinate frames.
- Filtering: voxel, pass-through, statistical outlier, radius outlier.
- Downsampling.
- Normal estimation.
- Segmentation; plane fitting/RANSAC (→ áp dụng §1.2).
- Clustering (Euclidean, DBSCAN).
- Registration: ICP và variants (point-to-plane, GICP); global registration (FPFH + RANSAC).

## 7.4. Learned Geometry
- Learned keypoints và matching (SuperPoint, LightGlue) so với ORB/SIFT.
- Learned optical flow (RAFT) so với Lucas-Kanade/Farnebäck.
- Khi nào nên dùng learned, khi nào nên giữ phương pháp hình học cổ điển.

## 7.5. 3D Object Perception
- 3D bounding boxes.
- Point-based networks (PointNet/PointNet++).
- Voxel-based và pillar-based representations (VoxelNet, PointPillars).
- Multi-view representations.
- 3D detection metrics (3D IoU, AP).
- 3D tracking concepts.

## 7.6. 3D Reconstruction
- Structure from Motion (COLMAP) ở mức sử dụng.
- TSDF fusion.
- [E] Neural reconstruction: NeRF, 3D Gaussian Splatting — dùng cho digital twin, mô phỏng, tạo dữ liệu.

> VO/VIO/SLAM và camera–LiDAR fusion: → Module 08.

**Thực hành bắt buộc**
- Chuyển depth image thành point cloud, có xử lý invalid depth.
- Xây dựng stereo depth demo; vẽ đường sai số độ sâu đo được so với công thức lý thuyết.
- Lọc, phân đoạn mặt sàn và cluster vật cản trong point cloud.
- Thực hiện ICP registration giữa hai lần quét.
- So sánh ORB với SuperPoint+LightGlue trên một chuỗi ảnh có thay đổi ánh sáng.
- Chạy một 3D detector trên KITTI (tập con).
- Tích hợp toàn bộ dưới dạng ROS 2 node (khung từ M06).

**Deliverable:** 3D Perception Pipeline (ROS 2) có visualization và benchmark.

**Exit criteria**
- [ ] Đường sai số độ sâu stereo đo thực tế nằm trong khoảng ±50% so với dự đoán lý thuyết; nếu lệch hơn, có phân tích nguyên nhân.
- [ ] ICP đạt RMSE và sai số pose được báo cáo trên cặp quét có ground truth (hoặc dữ liệu tổng hợp); có phân tích trường hợp hội tụ sai.
- [ ] Phân đoạn mặt sàn đúng trên ≥ 95% khung hình của một rosbag thử nghiệm.
- [ ] Báo cáo so sánh feature cổ điển và learned có số liệu: tỉ lệ inlier, thời gian chạy.
- [ ] 3D detector báo cáo AP trên tập con KITTI theo đúng protocol.

**Tài liệu tham khảo**
- Hartley & Zisserman – *Multiple View Geometry*, chương 9–12.
- H. Hirschmüller – *Stereo Processing by Semiglobal Matching and Mutual Information* (2008).
- Qi et al. – PointNet (2017); Lang et al. – PointPillars (2019).
- DeTone et al. – SuperPoint (2018); Lindenberger et al. – LightGlue (2023); Teed & Deng – RAFT (2020).
- Mildenhall et al. – NeRF (2020); Kerbl et al. – 3D Gaussian Splatting (2023).
- Tài liệu Open3D, PCL, COLMAP.

---

# MODULE 08 – State Estimation, Localization & Sensor Fusion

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

---

# MODULE 09 – Robotics Computer Vision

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

---

# MODULE 10 – CUDA, GPU & Edge AI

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

---

# MODULE 11 – Real-Time Vision Systems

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

---

# MODULE 12 – Advanced AI Perception & Spatial Intelligence

**Mục tiêu:** Nắm các hướng phát triển hiện đại, nhưng luôn phân biệt demo nghiên cứu với hệ thống có thể triển khai đáng tin cậy.

**Tầng:** Elective · **Thời lượng:** ~60 giờ · **Cấp độ:** L4–L5 · **Tiên quyết:** M05, M07

## 12.1. Foundation Models for Vision
- Vision-language models (VLM); image-text embedding; contrastive learning (CLIP).
- Zero-shot classification.
- Open-vocabulary detection (Grounding DINO, OWL-ViT).
- Promptable segmentation (SAM family).
- Visual question answering.
- Limitations, hallucination và confidence.
- Chi phí triển khai trên edge (kích thước, latency).

## 12.2. Scene Understanding
- Scene classification, object relationships, scene graph.
- Semantic mapping (→ dùng localization từ M08).
- Occupancy representation, free-space estimation.
- Dynamic/static object understanding.

## 12.3. Temporal Perception
- Video understanding, temporal attention.
- Motion representation, action recognition.
- Multi-frame feature aggregation, temporal consistency.
- Object permanence và occlusion reasoning.

## 12.4. 3D Foundation Models và Spatial Intelligence
- Point-cloud representation learning; 3D-language alignment.
- Open-vocabulary 3D perception (ví dụ hướng ConceptGraphs).
- Object-centric representation; geometry-aware reasoning; spatial relations.
- Affordance understanding.
- Grounding language in 3D scenes.
- [A] Scene memory và world model concepts.
- Generalization và domain shift.

**Thực hành bắt buộc**
- Xây dựng demo open-vocabulary image/3D perception.
- So sánh model chuyên biệt với foundation model trên cùng tập test.
- Đo độ ổn định của kết quả theo prompt, góc nhìn và điều kiện môi trường.
- Xây dựng một scene understanding pipeline nhỏ.

**Deliverable:** Spatial Perception Prototype kèm báo cáo giới hạn và failure modes.

**Exit criteria**
- [ ] Bảng so sánh model chuyên biệt và foundation model: accuracy, latency, bộ nhớ.
- [ ] Đo độ biến thiên kết quả với ≥ 5 cách diễn đạt prompt cho cùng đối tượng.
- [ ] Liệt kê ≥ 5 failure modes có ví dụ minh hoạ và đề xuất biện pháp giảm thiểu.

**Tài liệu tham khảo**
- Radford et al. – CLIP (2021); Kirillov et al. – Segment Anything (2023).
- Liu et al. – Grounding DINO (2023); Oquab et al. – DINOv2 (2023).
- Gu et al. – ConceptGraphs (2023).

---

# MODULE 13 – Simulation & Synthetic Data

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

---

# MODULE 14 – Autonomous Vehicle Computer Vision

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

---

# MODULE 15 – Humanoid Computer Vision

**Mục tiêu:** Hiểu perception cho robot hình người, nơi thị giác phải hỗ trợ tương tác với con người và môi trường 3D phức tạp.

**Tầng:** Elective · **Thời lượng:** ~80 giờ · **Cấp độ:** L4–L5 · **Tiên quyết:** M07, M09, M12

## 15.1. Human Perception
- Human detection và tracking.
- 2D/3D human pose estimation; body keypoints.
- Hand pose estimation.
- Face/head orientation concepts.
- Human-object interaction.

## 15.2. Eye-Hand Coordination
- Visual target localization.
- Hand-eye calibration (→ áp dụng §3.4).
- Reachability-aware perception.
- Object pose estimation (→ áp dụng §9.5).
- Visual feedback during manipulation.
- Active perception.

## 15.3. Humanoid Spatial Understanding
- Scene reconstruction (→ áp dụng §7.6).
- Object affordance.
- Contact-rich interaction cues.
- Support surface detection.
- Body-centric coordinate frames; egocentric perception.

## 15.4. Vision-Language-Action
- Language grounding (→ áp dụng §12.4).
- Object-centric task representation.
- VLA concepts (RT-2, OpenVLA và các hướng tương tự).
- Perception-action loop; closed-loop execution and verification.
- Failure recovery.

## 15.5. Whole-Body Perception
- Multi-camera perception: head-mounted, wrist cameras.
- Sensor fusion (→ áp dụng M08).
- Occlusion from robot body.
- Perception under locomotion; motion blur and vibration (→ áp dụng §3.2).

**Thực hành bắt buộc**
- Human pose estimation.
- Hand/object interaction demo.
- Object pose estimation cho thao tác.
- Xây dựng task grounding đơn giản từ câu lệnh tự nhiên.
- Đánh giá perception khi robot hoặc camera đang chuyển động.

**Deliverable:** Humanoid Vision Intelligence Prototype.

**Exit criteria**
- [ ] Pose estimation báo cáo PCK hoặc MPJPE trên dataset chuẩn và trên dữ liệu tự thu.
- [ ] Sai số 6D pose (ADD/ADD-S hoặc chỉ số BOP) được báo cáo cho đối tượng thao tác.
- [ ] So sánh định lượng chất lượng perception khi camera đứng yên và khi chuyển động.
- [ ] Task grounding thành công trên ≥ 80% bộ câu lệnh thử đã định nghĩa, có phân tích các trường hợp sai.

**Tài liệu tham khảo**
- Cao et al. – OpenPose (2019); Xu et al. – ViTPose (2022).
- Brohan et al. – RT-2 (2023); Kim et al. – OpenVLA (2024).
- Open X-Embodiment Collaboration (2023).

---

# LUỒNG T1 – Software Engineering & Quality

**Mục tiêu:** Xây dựng phần mềm CV có cấu trúc, kiểm thử được và có thể phát triển lâu dài — rèn **từ tháng đầu tiên**, không để đến cuối.

**Tầng:** Core · **Thời lượng:** ~120 giờ, chia theo phase

| Giai đoạn | Phase | Nội dung | Mốc bắt buộc |
|---|---|---|---|
| **T1.1** | 1 | Git workflow, cấu trúc repo, pytest, GoogleTest, CMake cơ bản, code style, pre-commit | Thư viện M01 và toolkit M02 có tests, chạy bằng một lệnh |
| **T1.2** | 2 | Chuyển notebook thành package; configuration-driven design; logging; CI (GitHub Actions/GitLab CI); Docker | SDK M05 có CI chạy test + lint trên mỗi commit |
| **T1.3** | 3–4 | Kiến trúc layered/plugin, interfaces, error handling; C++ production: RAII, ownership, thread safety, lock contention, SIMD concepts, ABI, CMake package, pybind11; model serving (preprocess/inference/postprocess, async, versioning) | C++ inference wrapper có benchmark tự động và sanitizer trong CI |
| **T1.4** | 4 | Static analysis (clang-tidy), code review checklist, tài liệu kiến trúc, release process | Capstone A có tài liệu kiến trúc và hướng dẫn build/deploy |

**Tài liệu tham khảo**
- S. Meyers – *Effective Modern C++*; C++ Core Guidelines.
- Winters, Manshreck, Wright – *Software Engineering at Google*.

---

# LUỒNG T2 – Data & Research Engineering

**Mục tiêu:** Làm chủ dữ liệu và quy trình nghiên cứu để không phụ thuộc mù quáng vào model có sẵn.

**Tầng:** Core · **Thời lượng:** ~60 giờ, chia theo phase

| Giai đoạn | Phase | Nội dung | Mốc bắt buộc |
|---|---|---|---|
| **T2.1** | 2 | Data collection strategy, sampling, labeling guidelines, annotation QA, dataset split, data provenance; experiment configuration, seed, metrics tracking (MLflow/W&B) | Dataset M05 có hướng dẫn gán nhãn, versioning (DVC) và mọi lần train được track |
| **T2.2** | 3 | Active learning: uncertainty sampling, hard example mining, human-in-the-loop, error-driven data collection; quản lý rosbag như dữ liệu | Một vòng active learning cải thiện chỉ số trên tập test, có số liệu |
| **T2.3** | 3–5 | Research literacy: đọc paper có hệ thống, phân biệt contribution và implementation detail, kiểm tra dataset/metric, reproduce baseline, so sánh công bằng, ablation study, chuyển kết quả nghiên cứu thành engineering requirements | Reproduce một baseline từ paper (sai lệch so với công bố ≤ 2 điểm hoặc có giải thích) + một ablation study |
| **T2.4** | 4–5 | Model registry, checkpoint management, privacy và data governance, license dataset | Model trong Capstone A truy được ngược về dataset version + config + commit |

**Tài liệu tham khảo**
- C. Huyen – *Designing Machine Learning Systems*.
- Tài liệu DVC, MLflow/Weights & Biases, CVAT/FiftyOne.

---

# LUỒNG T3 – Testing, Validation & Safety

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

---

# 5. Lộ trình triển khai

Giả định **~20 giờ/tuần (~85 giờ/tháng)**. Nếu chỉ có 10–12 giờ/tuần, thời gian kéo dài gần gấp đôi — nên giữ nguyên thứ tự và cắt bớt mục [E]/[A], không bỏ exit criteria.

| Phase | Thời gian | Module | Luồng xuyên suốt | Capstone | Giờ | Đầu ra |
|---|---|---|---|---|---:|---|
| **1 – Foundation** | Tháng 1–3 | M01, M02, M03 | T1.1 | — | ~260 | L1 |
| **2 – 2D AI Perception** | Tháng 4–6 | M04, M05 | T1.2, T2.1, T3.1 | — | ~280 | L2 |
| **3 – 3D, Estimation & Robotics** | Tháng 7–12 | M06, M07, M08, M09 | T1.3, T2.2, T2.3, T3.2 | Capstone A v0 (trên PC/rosbag/sim) | ~510 | L3 |
| **4 – Edge, Real-time & Production** | Tháng 13–16 | M10, M11 | T1.3, T1.4, T2.4, T3.3, T3.4 | Capstone A v1 (trên phần cứng đích) | ~360 | L4 |
| **5 – Specialization** (tuỳ chọn) | Tháng 17–20+ | M12, M13, M14 *hoặc* M15 | T2.3 | Capstone B *hoặc* C | ~290–340 | Hướng tới L5 |

**Điều kiện chuyển phase:** chỉ sang phase tiếp theo khi mọi module Core của phase hiện tại đã đạt exit criteria và mốc bắt buộc của các luồng trong phase đó đã hoàn thành.

## 5.1. Cách học mỗi tuần

- 20%: đọc lý thuyết và ghi chú.
- 50%: coding/thực hành.
- 20%: thí nghiệm, đo lường và phân tích lỗi.
- 10%: viết tài liệu, review và tổng kết.

Cuối mỗi tuần: commit, cập nhật nhật ký học (đã làm gì, đo được gì, vướng ở đâu). Cuối mỗi module: **Engineering Review** — tự trình bày lại module trong 15 phút như đang review với đồng nghiệp, đối chiếu từng exit criterion.

---

# 6. Ba Capstone Projects

Không làm cả ba dự án cùng lúc. Capstone A là **bắt buộc** và được xây dần từ Phase 3; Capstone B hoặc C chọn một, làm trong Phase 5, tái sử dụng nền tảng của A.

## CAPSTONE A – Autonomous Robot Perception (bắt buộc)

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

## CAPSTONE B – Autonomous Vehicle Perception (tuỳ chọn)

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

## CAPSTONE C – Humanoid Vision Intelligence (tuỳ chọn)

**Mục tiêu:** Xây dựng perception phục vụ tương tác giữa humanoid, con người và vật thể. **Tiên quyết:** Capstone A v1, M12, M15.

### Chức năng
- Human detection/tracking.
- Human pose estimation.
- Hand pose hoặc hand-object interaction.
- Object detection và 6D pose.
- Scene understanding.
- Spatial grounding.
- Vision-language task interpretation.
- Closed-loop perception verification.

### Tiêu chí đánh giá
- Pose/landmark metrics (PCK, MPJPE).
- Object pose error (ADD/ADD-S).
- Latency.
- Robustness khi camera chuyển động.
- Khả năng xử lý occlusion.
- Tính nhất quán giữa perception và hành động (tỉ lệ thao tác thành công do perception đúng).

**Kết quả:** Humanoid Vision Intelligence Prototype.

---

# 7. Phần cứng học tập và thực nghiệm

Không cần mua toàn bộ phần cứng ngay từ đầu. Mua theo phase:

| Phase | Nhóm | Phần cứng tham chiếu | Mục đích |
|---|---|---|---|
| 1 | Basic camera | USB camera/UVC | Image processing, 2D CV |
| 1 | Industrial camera | GigE Vision hoặc USB3 Vision có trigger | Exposure, trigger, industrial acquisition |
| 1 | Calibration tools | ChArUco in trên nền cứng phẳng, tripod | Camera calibration |
| 1–2 | Lighting | LED bar/ring | Image quality và industrial vision |
| 2 | GPU workstation | NVIDIA GPU ≥ 12 GB VRAM | Training, profiling, experiments |
| 3 | Depth/Stereo camera | RGB-D hoặc stereo có IMU | Depth, point cloud, VIO |
| 3 | LiDAR | 2D/3D LiDAR | Sensor fusion, robot perception |
| 3 | GNSS/RTK | Receiver RTK + nguồn hiệu chỉnh (base hoặc NTRIP) | Localization outdoor |
| 4 | Edge AI | Jetson Orin Nano/NX | Edge deployment |
| 4 | Đo công suất | Đồng hồ đo công suất DC | Benchmark năng lượng |

**Nguyên tắc chọn thiết bị**
- Ưu tiên có SDK, tài liệu kỹ thuật và driver Linux/ROS 2 tốt.
- Kiểm tra khả năng truy cập raw data và điều khiển exposure/gain.
- Kiểm tra timestamp, hardware trigger, PPS/PTP và synchronization.
- Tính trước bandwidth, nguồn cấp, nhiệt và EMI.
- Với sản phẩm thương mại, đánh giá vòng đời sản phẩm, độ sẵn có và điều kiện môi trường.

---

# 8. Dataset và tài nguyên thực hành

Chọn dataset theo đúng mục tiêu; không dùng một benchmark duy nhất để đại diện cho mọi điều kiện thực tế. **Luôn bổ sung dữ liệu tự thu** cho bài toán thật.

| Nhóm | Dataset | Dùng cho |
|---|---|---|
| 2D Vision | MNIST/Fashion-MNIST, CIFAR-10/100 | Nhập môn, M04 |
| | ImageNet, Open Images | Classification/recognition quy mô lớn |
| | COCO, Pascal VOC | Detection/segmentation, M05 |
| | MOT17/MOT20 | Tracking, §5.4 |
| Autonomous Driving | KITTI, nuScenes, Waymo Open, Argoverse 2 | 3D detection, tracking, M14 |
| | BDD100K, Cityscapes, Mapillary Vistas | Road segmentation, điều kiện đa dạng |
| Robotics & 3D | TUM RGB-D, EuRoC MAV, KITTI Odometry | VO/VIO/SLAM, M08 |
| | Hilti SLAM, Newer College | SLAM outdoor/công trường, LiDAR + camera + IMU |
| | ScanNet, SemanticKITTI | 3D scene understanding, M07, M12 |
| | Oxford RobotCar | Localization dài hạn, thay đổi mùa/thời tiết |
| 6D Pose | BOP (LineMOD, YCB-Video…) | §9.5, M15 |
| Human/Humanoid | COCO Keypoints, MPII, Human3.6M | Pose estimation |
| | FreiHAND, HO-3D | Hand pose, hand-object |
| | Ego4D, Open X-Embodiment | Egocentric perception, VLA |

**Công cụ annotation và inspection:** CVAT, Label Studio, FiftyOne, DVC.

**Lưu ý:** Luôn kiểm tra license, điều khoản sử dụng, quyền thương mại và điều kiện phân phối dữ liệu trước khi đưa dataset vào sản phẩm. Nhiều dataset ở trên **chỉ cho phép dùng phi thương mại**.

---

# 9. Chuẩn đầu ra và cách đánh giá

Không đánh giá bằng số lượng model đã chạy. Đánh giá bằng khả năng giải thích, triển khai, đo lường và xử lý lỗi.

| Tiêu chí | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Mathematics | Hiểu khái niệm | Áp dụng công thức | Giải bài toán geometry | Phân tích uncertainty/optimization | Thiết kế phương pháp |
| Image Processing | Dùng OpenCV | Tạo pipeline | Phân tích chất lượng | Tối ưu pipeline | Thiết kế imaging workflow |
| Deep Learning | Chạy pretrained | Fine-tune | Thiết kế training | Tối ưu/deploy | Đánh giá phương pháp mới |
| 3D Vision | Hiểu depth | Xử lý point cloud | Calibration/registration | Fusion/SLAM integration | Kiến trúc 3D perception |
| State Estimation | Hiểu Bayes, Gaussian | Dùng KF có sẵn | EKF/factor graph, đánh giá ATE | Fusion đa sensor trên robot thật | Thiết kế kiến trúc localization |
| Robotics | Hiểu ROS 2 | Tạo perception node | Tích hợp navigation | Real-time system | Thiết kế robot perception |
| Engineering | Script đơn giản | Package có cấu trúc | Tests/benchmark | Production/reliability | System architecture |

## 9.1. Definition of Done cho mỗi project

Một project chỉ được xem là hoàn thành khi có:

- [ ] Problem statement và phạm vi rõ ràng.
- [ ] Kiến trúc hệ thống.
- [ ] Dataset và cách thu thập/annotation (có version).
- [ ] Baseline có thể tái lập.
- [ ] Source code có cấu trúc.
- [ ] Unit/integration tests chạy trong CI.
- [ ] Metrics và benchmark.
- [ ] Đạt toàn bộ exit criteria của các module liên quan.
- [ ] Phân tích failure cases.
- [ ] Hướng dẫn build/run.
- [ ] Giới hạn và rủi ro đã biết.
- [ ] Kết quả chạy trên phần cứng mục tiêu nếu project yêu cầu deployment.

---

# 10. Nguyên tắc học Computer Vision trong thời đại AI

AI coding assistant và foundation models có thể tăng tốc đáng kể việc viết code, đọc paper, tạo pipeline, debug và thử nghiệm. Tuy nhiên, không nên đồng nhất việc tạo được một demo với việc làm chủ kỹ thuật.

## 10.1. Những việc AI có thể hỗ trợ mạnh
- Sinh code mẫu và boilerplate.
- Giải thích paper và repository.
- Viết script xử lý dữ liệu.
- Tạo training/evaluation pipeline ban đầu.
- Hỗ trợ debug và profiling.
- Chuyển đổi model và viết deployment wrapper.
- Tạo test cases và tài liệu.

## 10.2. Những năng lực con người vẫn phải làm chủ
- Xác định đúng bài toán và điều kiện vận hành.
- Chọn sensor, optics, lighting và vị trí lắp đặt.
- Xác định calibration và synchronization có đúng không.
- Phân biệt lỗi sensor, data, model và software.
- Đánh giá tính đúng đắn của metrics.
- Phát hiện data leakage và benchmark không công bằng.
- Đánh giá robustness và failure modes.
- Xác định trade-off latency, accuracy, power, cost và reliability.
- Chịu trách nhiệm cho quyết định release sản phẩm.

## 10.3. Quy tắc sử dụng AI hiệu quả
1. Yêu cầu AI giải thích giả định và giới hạn của giải pháp.
2. Không chấp nhận kết quả chỉ vì code chạy được.
3. Tạo test độc lập để xác minh.
4. Đo trên dữ liệu và phần cứng thực tế.
5. Dùng baseline đơn giản trước khi chọn kiến trúc phức tạp.
6. Ghi lại model version, dataset version, config và môi trường.
7. Review code, dependency, license và security.
8. Giữ hiểu biết nền tảng đủ sâu để phát hiện câu trả lời sai của AI.

## 10.4. Quy tắc riêng cho việc học
- Với các bài **tự cài đặt** trong M01, M02, §4.2, §8.1: tự viết trước, chỉ dùng AI để review sau.
- Exit criterion "giải thích được bằng lời" phải tự trả lời, không đọc lại câu trả lời của AI.

---

# 11. Thứ tự ưu tiên chuyên môn

Thứ tự ưu tiên **trùng với thứ tự học ở Mục 5** (v1.0 có mâu thuẫn giữa hai mục này):

1. **Core Foundation:** M01–M04 (+ T1.1).
2. **2D Perception:** M05 (+ T1.2, T2.1, T3.1).
3. **ROS 2, 3D Vision và State Estimation:** M06, M07, M08.
4. **Robotics Vision:** M09 + Capstone A v0.
5. **Edge/Real-time/Production:** M10, M11 + hoàn tất T1–T3 + Capstone A v1.
6. **Advanced & Simulation:** M12, M13.
7. **Domain Specialization:** M14 (Automotive) hoặc M15 (Humanoid) + Capstone B/C.

Lý do: Robotics Vision kết nối trực tiếp camera, depth, LiDAR, IMU, GNSS, ROS 2, localization và navigation. Nền tảng này tái sử dụng được khi mở rộng sang xe tự hành và humanoid. Production engineering được rèn liên tục qua các luồng T1–T3 nên đến Phase 4 chỉ còn phần đặc thù về GPU và real-time.

---

# 12. Checklist tổng thể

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

---

# 13. Kết luận

Computer Vision không chỉ là Deep Learning và cũng không chỉ là OpenCV. Một kỹ sư làm chủ CV ở cấp độ hệ thống cần hiểu đồng thời:

- **Imaging:** Sensor, optics, illumination, exposure và ISP.
- **Mathematics:** Geometry, optimization, probability và estimation.
- **Perception:** Classical CV, deep learning, 2D/3D understanding.
- **State Estimation:** Filtering, factor graph, VIO/SLAM, GNSS/RTK.
- **Robotics:** Coordinate frames, calibration, synchronization, sensor fusion và ROS 2.
- **Compute:** CPU, GPU, CUDA, memory và edge deployment.
- **Engineering:** Architecture, real-time, testing, validation và reliability.

Đích đến của chương trình không phải là biết thật nhiều model, mà là có khả năng thiết kế một hệ thống perception hoàn chỉnh: từ sensor tạo dữ liệu, xử lý và suy luận, đến việc cung cấp thông tin không gian đáng tin cậy cho robot hoặc phương tiện tự hành hành động trong thế giới thực.

---

# Phụ lục A – Thay đổi từ v1.0 sang v1.1

## A.1. Bảng đối chiếu module

| v1.0 | v1.1 | Ghi chú |
|---|---|---|
| M01 Mathematics | M01 | + robust estimation, Ceres, Sophus; Kalman chuyển sang §8.1 |
| M02 Digital Image Processing | M02 | Bayer chuyển về §3.1; wavelet → [A]; + image pyramid, panorama |
| M03 Camera & Imaging | M03 | Motion blur chuyển từ Optics; Camera Link/GMSL → [A]; + EMVA 1288 |
| M04 ML & DL | M04 | + tự cài backprop, mixed precision, PEFT; QAT thực hành ở §10.3 |
| M05 2D Perception | M05 | + MOT17, HOTA; Kalman tham chiếu §8.1 |
| M13 ROS 2 | **M06** | Đưa lên trước 3D/Robotics; phần Navigation chuyển về M09 |
| M06 3D Vision (6.1–6.4) | **M07** | + learned stereo/mono depth, learned matching/flow, 3D reconstruction (COLMAP, TSDF, NeRF, 3DGS) |
| M06 §6.5–6.6, M08 §8.2, M01 §1.3 (Kalman) | **M08 (mới)** | State Estimation, Localization & Sensor Fusion; + GNSS/RTK, factor graph, time sync, Kalibr |
| M08 Robotics CV | **M09** | Bỏ phần trùng với M06/M08; + negative obstacle, fail-safe |
| M12 CUDA/Edge | **M10** | + V4L2, Argus, GStreamer/DeepStream, VPI, Isaac ROS |
| M14 Real-Time | **M11** | + PREEMPT_RT [E], fault injection |
| M07 Advanced AI | **M12** | Thành Elective, học ở Phase 5 |
| — | **M13 (mới)** | Simulation & Synthetic Data |
| M09 Automotive | **M14** | Elective; + ISO 26262, SOTIF |
| M10 Humanoid | **M15** | Elective; + VLA cụ thể hơn |
| M11 Software Engineering | **Luồng T1** | Rèn từ Phase 1 thay vì tháng 14–18 |
| M16 Data & Research | **Luồng T2** | Rèn từ Phase 2 |
| M15 Testing & Validation | **Luồng T3** | Rèn từ Phase 2; + tiêu chuẩn ISO 3691-4, ISO 13482, UL 4600 |

## A.2. Lỗi đã sửa
1. Phase 3 (v1.0) ghi "Module 06–08" đã bao gồm Module 07, trong khi Phase 4 lại liệt kê Module 07 lần nữa.
2. Mục 11 (v1.0) xếp Module 07 sau Production, mâu thuẫn với bảng lộ trình.
3. Module 08 (v1.0) yêu cầu deliverable ROS 2 nhưng ROS 2 (Module 13) học sau.
4. Capstone A được khuyến nghị làm trước nhưng cần Module 12, 14 vốn nằm ở phase cuối.
5. Mục tiêu đào tạo số 7 nhắc GNSS/RTK nhưng không module nào dạy.
6. Mục 5.1 (v1.0) yêu cầu mỗi module có exit criteria nhưng chưa module nào có.

## A.3. Bổ sung mới
- Phân tầng Core/Elective/Awareness và số giờ cho từng module.
- Exit criteria đo được và tài liệu tham khảo cho từng module.
- Bảng "dạy một lần" (§4.1) để loại bỏ trùng lặp.
- Liên kết với các chương trình liên quan (§2.4).
- Thời lượng thực tế: Core ~1.400 giờ; chuyên sâu thêm ~300–450 giờ.
- Phần cứng mua theo phase; bổ sung GNSS/RTK, đo công suất.
- Dataset bổ sung: MOT17/20, Argoverse 2, Hilti SLAM, Newer College, BOP, Ego4D, Open X-Embodiment.

---

# Phụ lục B – Thay đổi từ v1.1 sang v1.2

1. M03: thực hành exposure/gain dùng detector pretrained, vì detection dạy ở §5.2 (Phase 2).
2. M06: thêm §6.5 Gazebo nhập môn, vì M09 và Capstone A v0 cần mô phỏng trước M13 (Phase 5). Tổng giờ M06 giữ nguyên ~50.
3. Chốt phiên bản stack (§3.2): Ubuntu 24.04, ROS 2 Jazzy, Python 3.12, JetPack 7.2.x.
4. Sửa giờ chuyên sâu cho khớp §4.0: ~290–340 giờ (trước ghi ~300–450).
