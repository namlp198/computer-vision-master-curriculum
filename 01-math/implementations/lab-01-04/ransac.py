"""RANSAC cho đường thẳng 2D và mặt phẳng 3D (LAB-01-04).

Mô hình là siêu phẳng n . p + d = 0 với ||n|| = 1, trả về mảng (n..., d).
"""
import numpy as np


def fit_hyperplane(points):
    """Total least-squares bằng SVD: dùng cho đường 2D và mặt phẳng 3D."""
    raise NotImplementedError("LAB-01-04: fit_hyperplane")


def distances(model, points):
    """Khoảng cách vuông góc từ mỗi điểm tới siêu phẳng."""
    raise NotImplementedError("LAB-01-04: distances")


def required_iterations(inlier_ratio, sample_size, confidence):
    """N = log(1 - p) / log(1 - w^s)."""
    raise NotImplementedError("LAB-01-04: required_iterations")


def ransac(points, threshold, confidence=0.999, max_iters=2000, rng=None):
    """Trả về (model, inlier_mask). Số vòng lặp tự thích nghi theo tỉ lệ inlier."""
    raise NotImplementedError("LAB-01-04: ransac")
