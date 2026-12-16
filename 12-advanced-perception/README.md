<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M12 — Advanced AI Perception & Spatial Intelligence

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [12.1](lessons/12.1-foundation-models-for-vision.md) | Foundation Models for Vision | khung |
| [12.2](lessons/12.2-scene-understanding.md) | Scene Understanding | khung |
| [12.3](lessons/12.3-temporal-perception.md) | Temporal Perception | khung |
| [12.4](lessons/12.4-3d-foundation-models-va-spatial-intelligence.md) | 3D Foundation Models và Spatial Intelligence | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-12-01](labs/LAB-12-01.md) | Xây dựng demo open-vocabulary image/3D perception. | khung |
| [LAB-12-02](labs/LAB-12-02.md) | So sánh model chuyên biệt với foundation model trên cùng tập test. | khung |
| [LAB-12-03](labs/LAB-12-03.md) | Đo độ ổn định của kết quả theo prompt, góc nhìn và điều kiện môi trường. | khung |
| [LAB-12-04](labs/LAB-12-04.md) | Xây dựng một scene understanding pipeline nhỏ. | khung |

## Đề cương (trích giáo trình)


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
