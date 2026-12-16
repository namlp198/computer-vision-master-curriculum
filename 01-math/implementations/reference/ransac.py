"""RANSAC cho đường thẳng 2D và mặt phẳng 3D (LAB-01-04).

Mô hình là siêu phẳng n . p + d = 0 với ||n|| = 1, trả về mảng (n..., d).
"""
import numpy as np


def fit_hyperplane(points):
    """Total least-squares bằng SVD: dùng cho đường 2D và mặt phẳng 3D."""
    points = np.asarray(points, dtype=float)
    centroid = points.mean(axis=0)
    _, s, Vt = np.linalg.svd(points - centroid, full_matrices=False)
    if s[points.shape[1] - 2] < 1e-12:
        raise ValueError("mẫu suy biến (các điểm trùng hoặc thẳng hàng)")
    n = Vt[-1]
    return np.append(n, -n @ centroid)


def distances(model, points):
    """Khoảng cách vuông góc từ mỗi điểm tới siêu phẳng."""
    return np.abs(np.asarray(points) @ model[:-1] + model[-1])


def required_iterations(inlier_ratio, sample_size, confidence):
    """N = log(1 - p) / log(1 - w^s)."""
    good = inlier_ratio**sample_size
    if good <= 0:
        return np.inf
    if good >= 1:
        return 1
    return int(np.ceil(np.log(1 - confidence) / np.log(1 - good)))


def ransac(points, threshold, confidence=0.999, max_iters=2000, rng=None):
    """Trả về (model, inlier_mask). Số vòng lặp tự thích nghi theo tỉ lệ inlier."""
    points = np.asarray(points, dtype=float)
    rng = np.random.default_rng() if rng is None else rng
    s = points.shape[1]
    if len(points) < s:
        raise ValueError("không đủ điểm")
    best_mask = None
    needed, i = max_iters, 0
    while i < min(needed, max_iters):
        i += 1
        sample = points[rng.choice(len(points), s, replace=False)]
        try:
            model = fit_hyperplane(sample)
        except ValueError:
            continue
        mask = distances(model, points) < threshold
        if best_mask is None or mask.sum() > best_mask.sum():
            best_mask = mask
            needed = required_iterations(mask.mean(), s, confidence)
    if best_mask is None:
        raise ValueError("mọi mẫu đều suy biến")
    model = fit_hyperplane(points[best_mask])
    return model, distances(model, points) < threshold
