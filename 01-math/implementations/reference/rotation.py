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
    x, y, z = np.asarray(w, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def vee(W):
    """Phép ngược của hat()."""
    return np.array([W[2, 1], W[0, 2], W[1, 0]], dtype=float)


def quat_normalize(q):
    """Chuẩn hóa về quaternion đơn vị; báo lỗi nếu độ dài gần 0."""
    q = np.asarray(q, dtype=float)
    n = np.linalg.norm(q)
    if n < EPS:
        raise ValueError("quaternion có độ dài 0")
    return q / n


def quat_multiply(q1, q2):
    """Tích Hamilton q1 * q2 (quay q2 trước, rồi q1)."""
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    return np.array([
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    ])


def quat_to_matrix(q):
    """Quaternion (w, x, y, z) -> ma trận quay."""
    w, x, y, z = quat_normalize(q)
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
    ])


def matrix_to_quat(R):
    """Ma trận quay -> quaternion với w >= 0 (phương pháp Shepperd).

    Chọn thành phần lớn nhất làm mẫu số để ổn định số ở mọi góc quay.
    """
    R = np.asarray(R, dtype=float)
    t = np.trace(R)
    candidates = [t, R[0, 0], R[1, 1], R[2, 2]]
    i = int(np.argmax(candidates))
    if i == 0:
        w = 0.5 * np.sqrt(1 + t)
        q = [w, (R[2, 1] - R[1, 2]) / (4 * w), (R[0, 2] - R[2, 0]) / (4 * w), (R[1, 0] - R[0, 1]) / (4 * w)]
    elif i == 1:
        x = 0.5 * np.sqrt(1 + 2 * R[0, 0] - t)
        q = [(R[2, 1] - R[1, 2]) / (4 * x), x, (R[0, 1] + R[1, 0]) / (4 * x), (R[0, 2] + R[2, 0]) / (4 * x)]
    elif i == 2:
        y = 0.5 * np.sqrt(1 + 2 * R[1, 1] - t)
        q = [(R[0, 2] - R[2, 0]) / (4 * y), (R[0, 1] + R[1, 0]) / (4 * y), y, (R[1, 2] + R[2, 1]) / (4 * y)]
    else:
        z = 0.5 * np.sqrt(1 + 2 * R[2, 2] - t)
        q = [(R[1, 0] - R[0, 1]) / (4 * z), (R[0, 2] + R[2, 0]) / (4 * z), (R[1, 2] + R[2, 1]) / (4 * z), z]
    q = quat_normalize(q)
    return -q if q[0] < 0 else q


def axis_angle_to_matrix(axis, angle):
    """Công thức Rodrigues. axis không cần chuẩn hóa sẵn."""
    axis = np.asarray(axis, dtype=float)
    n = np.linalg.norm(axis)
    if n < EPS:
        raise ValueError("trục quay có độ dài 0")
    K = hat(axis / n)
    return np.eye(3) + np.sin(angle) * K + (1 - np.cos(angle)) * K @ K


def matrix_to_axis_angle(R):
    """Ma trận quay -> (trục đơn vị, góc trong [0, pi]). Góc 0 trả trục z."""
    q = matrix_to_quat(R)
    s = np.linalg.norm(q[1:])
    if s < EPS:
        return np.array([0.0, 0.0, 1.0]), 0.0
    return q[1:] / s, float(2 * np.arctan2(s, q[0]))


def so3_exp(w):
    """Exp map: vector quay (rad) -> ma trận quay."""
    w = np.asarray(w, dtype=float)
    theta = np.linalg.norm(w)
    W = hat(w)
    if theta < 1e-8:
        return np.eye(3) + W + 0.5 * W @ W
    return np.eye(3) + np.sin(theta) / theta * W + (1 - np.cos(theta)) / theta**2 * W @ W


def so3_log(R):
    """Log map: ma trận quay -> vector quay với độ dài trong [0, pi]."""
    q = matrix_to_quat(R)
    s = np.linalg.norm(q[1:])
    if s < 1e-10:
        return 2 * q[1:] / q[0]
    return 2 * np.arctan2(s, q[0]) * q[1:] / s


def euler_to_matrix(yaw, pitch, roll):
    """Euler ZYX -> ma trận quay."""
    cy, sy = np.cos(yaw), np.sin(yaw)
    cp, sp = np.cos(pitch), np.sin(pitch)
    cr, sr = np.cos(roll), np.sin(roll)
    Rz = np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]])
    Ry = np.array([[cp, 0, sp], [0, 1, 0], [-sp, 0, cp]])
    Rx = np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])
    return Rz @ Ry @ Rx


def matrix_to_euler(R):
    """Ma trận quay -> (yaw, pitch, roll). Tại gimbal lock đặt roll = 0."""
    cp = np.hypot(R[0, 0], R[1, 0])
    pitch = np.arctan2(-R[2, 0], cp)
    if cp < 1e-9:
        return float(np.arctan2(-R[0, 1], R[1, 1])), float(pitch), 0.0
    return float(np.arctan2(R[1, 0], R[0, 0])), float(pitch), float(np.arctan2(R[2, 1], R[2, 2]))


def slerp(q0, q1, alpha):
    """Nội suy cầu giữa hai quaternion theo cung ngắn nhất."""
    q0, q1 = quat_normalize(q0), quat_normalize(q1)
    dot = float(np.dot(q0, q1))
    if dot < 0:
        q1, dot = -q1, -dot
    if dot > 1 - 1e-10:
        return quat_normalize((1 - alpha) * q0 + alpha * q1)
    theta = np.arccos(dot)
    return (np.sin((1 - alpha) * theta) * q0 + np.sin(alpha * theta) * q1) / np.sin(theta)
