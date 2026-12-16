"""Mô hình camera pinhole với méo radial-tangential (LAB-01-05).

Frame camera kiểu OpenCV: x sang phải, y xuống dưới, z hướng về phía trước.
dist = (k1, k2, p1, p2, k3), cùng thứ tự với OpenCV.
"""
import numpy as np

from se3 import from_homogeneous, transform_points

NO_DISTORTION = (0.0, 0.0, 0.0, 0.0, 0.0)


def distort(xn, dist):
    """Áp méo lên tọa độ chuẩn hóa (N, 2)."""
    k1, k2, p1, p2, k3 = dist
    x, y = xn[:, 0], xn[:, 1]
    r2 = x * x + y * y
    radial = 1 + k1 * r2 + k2 * r2**2 + k3 * r2**3
    xd = x * radial + 2 * p1 * x * y + p2 * (r2 + 2 * x * x)
    yd = y * radial + p1 * (r2 + 2 * y * y) + 2 * p2 * x * y
    return np.column_stack([xd, yd])


def undistort(xd, dist, iters=20):
    """Khử méo bằng lặp điểm bất động; chỉ hội tụ khi méo không quá lớn."""
    k1, k2, p1, p2, k3 = dist
    xn = xd.copy()
    for _ in range(iters):
        x, y = xn[:, 0], xn[:, 1]
        r2 = x * x + y * y
        radial = 1 + k1 * r2 + k2 * r2**2 + k3 * r2**3
        dx = 2 * p1 * x * y + p2 * (r2 + 2 * x * x)
        dy = p1 * (r2 + 2 * y * y) + 2 * p2 * x * y
        xn = (xd - np.column_stack([dx, dy])) / radial[:, None]
    return xn


def project(points, K, dist=NO_DISTORTION, T_cam_world=None):
    """Chiếu điểm 3D (N, 3) lên ảnh, trả về pixel (N, 2)."""
    points = np.atleast_2d(np.asarray(points, dtype=float))
    if T_cam_world is not None:
        points = transform_points(T_cam_world, points)
    if np.any(points[:, 2] <= 0):
        raise ValueError("có điểm nằm sau hoặc trên mặt phẳng camera")
    xd = distort(from_homogeneous(points), dist)
    return xd * [K[0, 0], K[1, 1]] + [K[0, 2], K[1, 2]]


def back_project(pixels, depth, K, dist=NO_DISTORTION):
    """Pixel (N, 2) và độ sâu z (N,) -> điểm 3D trong frame camera."""
    pixels = np.atleast_2d(np.asarray(pixels, dtype=float))
    xd = (pixels - [K[0, 2], K[1, 2]]) / [K[0, 0], K[1, 1]]
    xn = undistort(xd, dist)
    z = np.asarray(depth, dtype=float).reshape(-1, 1)
    return np.hstack([xn * z, z])


def projection_jacobian(point_cam, K, dist=NO_DISTORTION):
    """Jacobian 2x3 của pixel theo điểm trong frame camera."""
    X, Y, Z = point_cam
    x, y = X / Z, Y / Z
    k1, k2, p1, p2, k3 = dist
    r2 = x * x + y * y
    radial = 1 + k1 * r2 + k2 * r2**2 + k3 * r2**3
    d_radial = k1 + 2 * k2 * r2 + 3 * k3 * r2**2  # d radial / d r2
    J_dist = np.array([
        [radial + 2 * x * x * d_radial + 2 * p1 * y + 6 * p2 * x, 2 * x * y * d_radial + 2 * p1 * x + 2 * p2 * y],
        [2 * x * y * d_radial + 2 * p1 * x + 2 * p2 * y, radial + 2 * y * y * d_radial + 6 * p1 * y + 2 * p2 * x],
    ])
    J_norm = np.array([[1 / Z, 0, -x / Z], [0, 1 / Z, -y / Z]])
    return np.diag([K[0, 0], K[1, 1]]) @ J_dist @ J_norm


def triangulate(P1, P2, x1, x2):
    """Triangulation tuyến tính (DLT) một điểm từ hai ma trận chiếu 3x4."""
    A = np.array([
        x1[0] * P1[2] - P1[0],
        x1[1] * P1[2] - P1[1],
        x2[0] * P2[2] - P2[0],
        x2[1] * P2[2] - P2[1],
    ])
    X = np.linalg.svd(A)[2][-1]
    return X[:3] / X[3]
