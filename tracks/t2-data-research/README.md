<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# T2 — Data & Research Engineering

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
