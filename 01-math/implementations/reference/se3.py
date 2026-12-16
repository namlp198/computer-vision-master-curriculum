"""Biến đổi rigid-body SE(3) (LAB-01-02).

T_ab (4x4) đổi tọa độ điểm từ frame b sang frame a: p_a = T_ab @ p_b.
Vector twist xi = (v, w): phần tịnh tiến đứng trước, giống Sophus.
"""
import numpy as np

from rotation import hat, so3_exp, so3_log


def to_homogeneous(points):
    """(N, D) -> (N, D+1) bằng cách thêm cột 1."""
    points = np.atleast_2d(np.asarray(points, dtype=float))
    return np.hstack([points, np.ones((len(points), 1))])


def from_homogeneous(points_h):
    """(N, D+1) -> (N, D) bằng cách chia cho thành phần cuối."""
    points_h = np.atleast_2d(np.asarray(points_h, dtype=float))
    w = points_h[:, -1:]
    if np.any(np.abs(w) < 1e-12):
        raise ValueError("điểm ở vô cực không đổi được về tọa độ thường")
    return points_h[:, :-1] / w


def make_transform(R, t):
    """Ghép R (3x3) và t (3,) thành ma trận 4x4."""
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = t
    return T


def inverse(T):
    """Nghịch đảo dạng đóng: [R^T, -R^T t]. Không dùng np.linalg.inv."""
    R, t = T[:3, :3], T[:3, 3]
    return make_transform(R.T, -R.T @ t)


def compose(*transforms):
    """compose(T_ab, T_bc, ...) = T_ab @ T_bc @ ..."""
    out = np.eye(4)
    for T in transforms:
        out = out @ T
    return out


def transform_points(T, points):
    """Áp T lên mảng điểm (N, 3)."""
    points = np.atleast_2d(np.asarray(points, dtype=float))
    return points @ T[:3, :3].T + T[:3, 3]


def left_jacobian(w):
    """Jacobian trái của SO(3), dùng trong exp/log của SE(3)."""
    w = np.asarray(w, dtype=float)
    theta = np.linalg.norm(w)
    W = hat(w)
    if theta < 1e-5:
        return np.eye(3) + 0.5 * W + W @ W / 6
    return (np.eye(3) + (1 - np.cos(theta)) / theta**2 * W
            + (theta - np.sin(theta)) / theta**3 * W @ W)


def se3_exp(xi):
    """Exp map: twist (6,) -> ma trận 4x4."""
    xi = np.asarray(xi, dtype=float)
    v, w = xi[:3], xi[3:]
    return make_transform(so3_exp(w), left_jacobian(w) @ v)


def se3_log(T):
    """Log map: ma trận 4x4 -> twist (6,)."""
    w = so3_log(T[:3, :3])
    v = np.linalg.solve(left_jacobian(w), T[:3, 3])
    return np.concatenate([v, w])


def interpolate(T0, T1, alpha):
    """Nội suy pose trên manifold: T0 @ exp(alpha * log(T0^-1 T1))."""
    return T0 @ se3_exp(alpha * se3_log(inverse(T0) @ T1))
