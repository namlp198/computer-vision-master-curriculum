"""Biến đổi rigid-body SE(3) (LAB-01-02).

T_ab (4x4) đổi tọa độ điểm từ frame b sang frame a: p_a = T_ab @ p_b.
Vector twist xi = (v, w): phần tịnh tiến đứng trước, giống Sophus.
"""
import numpy as np

from rotation import hat, so3_exp, so3_log


def to_homogeneous(points):
    """(N, D) -> (N, D+1) bằng cách thêm cột 1."""
    raise NotImplementedError("LAB-01-02: to_homogeneous")


def from_homogeneous(points_h):
    """(N, D+1) -> (N, D) bằng cách chia cho thành phần cuối."""
    raise NotImplementedError("LAB-01-02: from_homogeneous")


def make_transform(R, t):
    """Ghép R (3x3) và t (3,) thành ma trận 4x4."""
    raise NotImplementedError("LAB-01-02: make_transform")


def inverse(T):
    """Nghịch đảo dạng đóng: [R^T, -R^T t]. Không dùng np.linalg.inv."""
    raise NotImplementedError("LAB-01-02: inverse")


def compose(*transforms):
    """compose(T_ab, T_bc, ...) = T_ab @ T_bc @ ..."""
    raise NotImplementedError("LAB-01-02: compose")


def transform_points(T, points):
    """Áp T lên mảng điểm (N, 3)."""
    raise NotImplementedError("LAB-01-02: transform_points")


def left_jacobian(w):
    """Jacobian trái của SO(3), dùng trong exp/log của SE(3)."""
    raise NotImplementedError("LAB-01-02: left_jacobian")


def se3_exp(xi):
    """Exp map: twist (6,) -> ma trận 4x4."""
    raise NotImplementedError("LAB-01-02: se3_exp")


def se3_log(T):
    """Log map: ma trận 4x4 -> twist (6,)."""
    raise NotImplementedError("LAB-01-02: se3_log")


def interpolate(T0, T1, alpha):
    """Nội suy pose trên manifold: T0 @ exp(alpha * log(T0^-1 T1))."""
    raise NotImplementedError("LAB-01-02: interpolate")
