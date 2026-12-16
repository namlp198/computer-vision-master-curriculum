<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M15 — Humanoid Computer Vision

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [15.1](lessons/15.1-human-perception.md) | Human Perception | khung |
| [15.2](lessons/15.2-eye-hand-coordination.md) | Eye-Hand Coordination | khung |
| [15.3](lessons/15.3-humanoid-spatial-understanding.md) | Humanoid Spatial Understanding | khung |
| [15.4](lessons/15.4-vision-language-action.md) | Vision-Language-Action | khung |
| [15.5](lessons/15.5-whole-body-perception.md) | Whole-Body Perception | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-15-01](labs/LAB-15-01.md) | Human pose estimation. | khung |
| [LAB-15-02](labs/LAB-15-02.md) | Hand/object interaction demo. | khung |
| [LAB-15-03](labs/LAB-15-03.md) | Object pose estimation cho thao tác. | khung |
| [LAB-15-04](labs/LAB-15-04.md) | Xây dựng task grounding đơn giản từ câu lệnh tự nhiên. | khung |
| [LAB-15-05](labs/LAB-15-05.md) | Đánh giá perception khi robot hoặc camera đang chuyển động. | khung |

## Đề cương (trích giáo trình)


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
