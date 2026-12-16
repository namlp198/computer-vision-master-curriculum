"""Mô hình camera pinhole với méo radial-tangential (LAB-01-05).

Frame camera kiểu OpenCV: x sang phải, y xuống dưới, z hướng về phía trước.
dist = (k1, k2, p1, p2, k3), cùng thứ tự với OpenCV.
"""
import numpy as np

from se3 import from_homogeneous, transform_points

NO_DISTORTION = (0.0, 0.0, 0.0, 0.0, 0.0)


def distort(xn, dist):
    """Áp méo lên tọa độ chuẩn hóa (N, 2)."""
    raise NotImplementedError("LAB-01-05: distort")


def undistort(xd, dist, iters=20):
    """Khử méo bằng lặp điểm bất động; chỉ hội tụ khi méo không quá lớn."""
    raise NotImplementedError("LAB-01-05: undistort")


def project(points, K, dist=NO_DISTORTION, T_cam_world=None):
    """Chiếu điểm 3D (N, 3) lên ảnh, trả về pixel (N, 2)."""
    raise NotImplementedError("LAB-01-05: project")


def back_project(pixels, depth, K, dist=NO_DISTORTION):
    """Pixel (N, 2) và độ sâu z (N,) -> điểm 3D trong frame camera."""
    raise NotImplementedError("LAB-01-05: back_project")


def projection_jacobian(point_cam, K, dist=NO_DISTORTION):
    """Jacobian 2x3 của pixel theo điểm trong frame camera."""
    raise NotImplementedError("LAB-01-05: projection_jacobian")


def triangulate(P1, P2, x1, x2):
    """Triangulation tuyến tính (DLT) một điểm từ hai ma trận chiếu 3x4."""
    raise NotImplementedError("LAB-01-05: triangulate")
