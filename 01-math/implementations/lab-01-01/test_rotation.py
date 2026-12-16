import numpy as np
import pytest

import rotation as rot

TOL = 1e-9


def random_rotations():
    rng = np.random.default_rng(1)
    cases = [np.zeros(3), np.array([1e-11, 0, 0]), np.array([1e-6, -2e-6, 1e-6])]
    for _ in range(200):
        a = rng.normal(size=3)
        cases.append(a / np.linalg.norm(a) * rng.uniform(0, np.pi))
    # Sát 180 độ, nơi công thức dùng trace bị mất chính xác
    for axis in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, -2, 3]):
        a = np.asarray(axis, float) / np.linalg.norm(axis)
        cases += [a * np.pi, a * (np.pi - 1e-7)]
    return cases


def assert_rotation(R):
    assert np.abs(R.T @ R - np.eye(3)).max() < TOL
    assert abs(np.linalg.det(R) - 1) < TOL


def test_hat_vee():
    a, b = np.array([1.0, 2, 3]), np.array([-4.0, 5, 0.5])
    assert np.allclose(rot.hat(a) @ b, np.cross(a, b))
    assert np.allclose(rot.vee(rot.hat(a)), a)


@pytest.mark.parametrize("w", random_rotations())
def test_round_trips(w):
    R = rot.so3_exp(w)
    assert_rotation(R)
    q = rot.matrix_to_quat(R)
    assert q[0] >= 0 and abs(np.linalg.norm(q) - 1) < TOL
    assert np.abs(rot.quat_to_matrix(q) - R).max() < TOL
    axis, angle = rot.matrix_to_axis_angle(R)
    assert 0 <= angle <= np.pi + TOL
    assert np.abs(rot.axis_angle_to_matrix(axis, angle) - R).max() < TOL
    assert np.abs(rot.so3_exp(rot.so3_log(R)) - R).max() < TOL


def test_quat_multiply_matches_matrix_product():
    R1, R2 = rot.so3_exp([0.3, -1.0, 0.5]), rot.so3_exp([2.0, 0.1, -0.4])
    q = rot.quat_multiply(rot.matrix_to_quat(R1), rot.matrix_to_quat(R2))
    assert np.abs(rot.quat_to_matrix(q) - R1 @ R2).max() < TOL


def test_euler_round_trip_and_gimbal_lock():
    ypr = (0.7, -0.4, 1.2)
    assert np.allclose(rot.matrix_to_euler(rot.euler_to_matrix(*ypr)), ypr)
    for pitch in (np.pi / 2, -np.pi / 2):
        R = rot.euler_to_matrix(0.7, pitch, 0.3)
        assert np.abs(rot.euler_to_matrix(*rot.matrix_to_euler(R)) - R).max() < 1e-7


def test_slerp():
    q0 = rot.matrix_to_quat(np.eye(3))
    q1 = rot.matrix_to_quat(rot.so3_exp([0, 0, 1.0]))
    half = rot.quat_to_matrix(rot.slerp(q0, q1, 0.5))
    assert np.abs(half - rot.so3_exp([0, 0, 0.5])).max() < TOL
    # -q1 là cùng phép quay: vẫn phải đi theo cung ngắn
    assert np.abs(rot.quat_to_matrix(rot.slerp(q0, -q1, 0.5)) - half).max() < TOL
    assert np.allclose(rot.slerp(q1, q1, 0.3), q1)


def test_invalid_input():
    with pytest.raises(ValueError):
        rot.quat_normalize([0, 0, 0, 0])
    with pytest.raises(ValueError):
        rot.axis_angle_to_matrix([0, 0, 0], 1.0)
    axis, angle = rot.matrix_to_axis_angle(np.eye(3))
    assert angle == 0 and np.allclose(axis, [0, 0, 1])
