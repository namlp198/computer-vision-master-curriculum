<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M05 — 2D Computer Vision & AI Perception

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [5.1](lessons/5.1-image-classification.md) | Image Classification | khung |
| [5.2](lessons/5.2-object-detection.md) | Object Detection | khung |
| [5.3](lessons/5.3-image-segmentation.md) | Image Segmentation | khung |
| [5.4](lessons/5.4-object-tracking.md) | Object Tracking | khung |
| [5.5](lessons/5.5-ocr-va-document-vision.md) | OCR và Document Vision | khung |
| [5.6](lessons/5.6-industrial-vision.md) | Industrial Vision | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-05-01](labs/LAB-05-01.md) | Xây dựng object detection pipeline trên dataset tự thu thập. | khung |
| [LAB-05-02](labs/LAB-05-02.md) | Xây dựng segmentation pipeline. | khung |
| [LAB-05-03](labs/LAB-05-03.md) | Xây dựng multi-object tracking pipeline. | khung |
| [LAB-05-04](labs/LAB-05-04.md) | Xây dựng OCR pipeline có bước validation. | khung |
| [LAB-05-05](labs/LAB-05-05.md) | Thực hiện error analysis với dữ liệu thực tế. | khung |

## Đề cương (trích giáo trình)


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
