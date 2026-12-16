"""Biểu diễn phép quay 3D (LAB-01-01).

Quy ước dùng trong toàn thư viện:
- Ma trận quay R (3x3) đổi tọa độ: p_a = R_ab @ p_b.
- Quaternion theo thứ tự (w, x, y, z), tích Hamilton.
- Euler ZYX: R = Rz(yaw) @ Ry(pitch) @ Rx(roll).
"""
import numpy as np

EPS = 1e-12


def hat(w):
    """Ma trận phản đối xứng [w]x sao cho hat(w) @ v == cross(w, v)."""
    raise NotImplementedError("LAB-01-01: hat")


def vee(W):
    """Phép ngược của hat()."""
    return np.array([W[2, 1], W[0, 2], W[1, 0]], dtype=float)


def quat_normalize(q):
    """Chuẩn hóa về quaternion đơn vị; báo lỗi nếu độ dài gần 0."""
    raise NotImplementedError("LAB-01-01: quat_normalize")


def quat_multiply(q1, q2):
    """Tích Hamilton q1 * q2 (quay q2 trước, rồi q1)."""
    raise NotImplementedError("LAB-01-01: quat_multiply")


def quat_to_matrix(q):
    """Quaternion (w, x, y, z) -> ma trận quay."""
    raise NotImplementedError("LAB-01-01: quat_to_matrix")


def matrix_to_quat(R):
    """Ma trận quay -> quaternion với w >= 0 (phương pháp Shepperd).

    Chọn thành phần lớn nhất làm mẫu số để ổn định số ở mọi góc quay.
    """
    raise NotImplementedError("LAB-01-01: matrix_to_quat")


def axis_angle_to_matrix(axis, angle):
    """Công thức Rodrigues. axis không cần chuẩn hóa sẵn."""
    raise NotImplementedError("LAB-01-01: axis_angle_to_matrix")


def matrix_to_axis_angle(R):
    """Ma trận quay -> (trục đơn vị, góc trong [0, pi]). Góc 0 trả trục z."""
    raise NotImplementedError("LAB-01-01: matrix_to_axis_angle")


def so3_exp(w):
    """Exp map: vector quay (rad) -> ma trận quay."""
    raise NotImplementedError("LAB-01-01: so3_exp")


def so3_log(R):
    """Log map: ma trận quay -> vector quay với độ dài trong [0, pi]."""
    raise NotImplementedError("LAB-01-01: so3_log")


def euler_to_matrix(yaw, pitch, roll):
    """Euler ZYX -> ma trận quay."""
    raise NotImplementedError("LAB-01-01: euler_to_matrix")


def matrix_to_euler(R):
    """Ma trận quay -> (yaw, pitch, roll). Tại gimbal lock đặt roll = 0."""
    raise NotImplementedError("LAB-01-01: matrix_to_euler")


def slerp(q0, q1, alpha):
    """Nội suy cầu giữa hai quaternion theo cung ngắn nhất."""
    raise NotImplementedError("LAB-01-01: slerp")
