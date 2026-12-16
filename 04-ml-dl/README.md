<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M04 — Machine Learning & Deep Learning

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [4.1](lessons/4.1-machine-learning-fundamentals.md) | Machine Learning Fundamentals | khung |
| [4.2](lessons/4.2-neural-network.md) | Neural Network | khung |
| [4.3](lessons/4.3-cnn.md) | CNN | khung |
| [4.4](lessons/4.4-modern-deep-learning.md) | Modern Deep Learning | khung |
| [4.5](lessons/4.5-training-engineering.md) | Training Engineering | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-04-01](labs/LAB-04-01.md) | Tự cài backpropagation cho MLP nhỏ bằng NumPy, so sánh gradient với PyTorch. | khung |
| [LAB-04-02](labs/LAB-04-02.md) | Train một image classifier từ đầu. | khung |
| [LAB-04-03](labs/LAB-04-03.md) | Fine-tune một pretrained model. | khung |
| [LAB-04-04](labs/LAB-04-04.md) | So sánh augmentation và optimizer. | khung |
| [LAB-04-05](labs/LAB-04-05.md) | Phân tích lỗi theo class và theo điều kiện ảnh. | khung |
| [LAB-04-06](labs/LAB-04-06.md) | Lưu lại đầy đủ cấu hình để tái lập training. | khung |

## Đề cương (trích giáo trình)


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
