<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M02 — Digital Image Processing

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [2.1](lessons/2.1-image-fundamentals.md) | Image Fundamentals | khung |
| [2.2](lessons/2.2-spatial-filtering.md) | Spatial Filtering | khung |
| [2.3](lessons/2.3-frequency-domain.md) | Frequency Domain | khung |
| [2.4](lessons/2.4-morphology.md) | Morphology | khung |
| [2.5](lessons/2.5-segmentation-va-feature-extraction-truyen-thong.md) | Segmentation và Feature Extraction truyền thống | khung |
| [2.6](lessons/2.6-image-quality.md) | Image Quality | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-02-01](labs/LAB-02-01.md) | Xây dựng chương trình đánh giá chất lượng ảnh. | khung |
| [LAB-02-02](labs/LAB-02-02.md) | Phát hiện ảnh mờ, thiếu sáng, cháy sáng và tương phản thấp. | khung |
| [LAB-02-03](labs/LAB-02-03.md) | Xây dựng pipeline tiền xử lý ảnh cho OCR hoặc inspection. | khung |
| [LAB-02-04](labs/LAB-02-04.md) | So sánh ảnh 8-bit và 12-bit trong một tình huống thực tế (vùng tối, vùng sáng gắt). | khung |
| [LAB-02-05](labs/LAB-02-05.md) | Ghép ảnh panorama hai ảnh bằng ORB + homography. | khung |

## Đề cương (trích giáo trình)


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
