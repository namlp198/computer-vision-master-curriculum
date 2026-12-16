<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M03 — Camera & Imaging System Engineering

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [3.1](lessons/3.1-image-sensor.md) | Image Sensor | khung |
| [3.2](lessons/3.2-optics.md) | Optics | khung |
| [3.3](lessons/3.3-camera-interfaces.md) | Camera Interfaces | khung |
| [3.4](lessons/3.4-camera-calibration.md) | Camera Calibration | khung |
| [3.5](lessons/3.5-isp-image-signal-processing.md) | ISP – Image Signal Processing | khung |
| [3.6](lessons/3.6-camera-system-design.md) | Camera System Design | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-03-01](labs/LAB-03-01.md) | Calibrate một camera công nghiệp (và một stereo pair nếu có). | khung |
| [LAB-03-02](labs/LAB-03-02.md) | Đo FOV thực tế và so sánh với tính toán. | khung |
| [LAB-03-03](labs/LAB-03-03.md) | Đánh giá ảnh hưởng exposure/gain/lighting tới detection (dùng detector pretrained có sẵn, chỉ chạy inference; lý thuyết và huấn luyện học ở §5.2). | khung |
| [LAB-03-04](labs/LAB-03-04.md) | Xây dựng camera acquisition pipeline có điều khiển exposure/gain. | khung |
| [LAB-03-05](labs/LAB-03-05.md) | Đo bandwidth và latency glass-to-host của đường truyền camera (ví dụ chụp đồng hồ/LED nhấp nháy). | khung |

## Đề cương (trích giáo trình)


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
