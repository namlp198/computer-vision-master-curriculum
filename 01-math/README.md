<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M01 — Mathematics for Computer Vision

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [1.1](lessons/1.1-linear-algebra.md) | Linear Algebra | đã viết |
| [1.2](lessons/1.2-calculus-optimization-va-robust-estimation.md) | Calculus, Optimization và Robust Estimation | đã viết |
| [1.3](lessons/1.3-probability-va-statistics.md) | Probability và Statistics | đã viết |
| [1.4](lessons/1.4-geometry.md) | Geometry | đã viết |
| [1.5](lessons/1.5-3d-rotation-va-pose.md) | 3D Rotation và Pose | đã viết |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-01-01](labs/LAB-01-01.md) | Viết thư viện chuyển đổi tọa độ 2D/3D và biểu diễn rotation (NumPy + Eigen/Sophus). | đã viết |
| [LAB-01-02](labs/LAB-01-02.md) | Cài đặt phép biến đổi rigid-body, compose/inverse SE(3). | đã viết |
| [LAB-01-03](labs/LAB-01-03.md) | Tự giải least-squares tuyến tính và Levenberg–Marquardt cho bài toán fitting có nhiễu. | đã viết |
| [LAB-01-04](labs/LAB-01-04.md) | Cài RANSAC fitting đường thẳng/mặt phẳng; so sánh với least-squares khi có 30% outlier. | đã viết |
| [LAB-01-05](labs/LAB-01-05.md) | Mô phỏng camera projection từ điểm 3D sang ảnh 2D. | đã viết |

## Đề cương (trích giáo trình)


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
