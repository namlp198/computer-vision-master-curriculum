import numpy as np
import pytest

import se3

TOL = 1e-9


def random_twists():
    rng = np.random.default_rng(2)
    out = [np.zeros(6), np.array([1, 2, 3, 1e-9, 0, 0])]
    for _ in range(100):
        w = rng.normal(size=3)
        w *= rng.uniform(0, 3.1) / np.linalg.norm(w)
        out.append(np.concatenate([rng.uniform(-10, 10, 3), w]))
    return out


@pytest.mark.parametrize("xi", random_twists())
def test_inverse_and_exp_log(xi):
    T = se3.se3_exp(xi)
    assert np.abs(T @ se3.inverse(T) - np.eye(4)).max() < TOL
    assert np.abs(se3.inverse(T) @ T - np.eye(4)).max() < TOL
    assert np.abs(se3.se3_exp(se3.se3_log(T)) - T).max() < TOL


def test_exp_matches_series():
    from rotation import hat

    xi = np.array([0.5, -1.0, 2.0, 0.3, 0.2, -0.4])
    A = np.zeros((4, 4))
    A[:3, :3], A[:3, 3] = hat(xi[3:]), xi[:3]
    term, total = np.eye(4), np.eye(4)
    for k in range(1, 30):
        term = term @ A / k
        total = total + term
    assert np.abs(se3.se3_exp(xi) - total).max() < TOL


def test_compose_and_points():
    T_ab = se3.se3_exp([1, 0, 0, 0, 0, np.pi / 2])
    T_bc = se3.se3_exp([0, 2, 0, 0.1, 0, 0])
    p_c = np.array([[1.0, 2, 3], [-1, 0, 4]])
    direct = se3.transform_points(se3.compose(T_ab, T_bc), p_c)
    chained = se3.transform_points(T_ab, se3.transform_points(T_bc, p_c))
    assert np.abs(direct - chained).max() < TOL
    via_h = se3.from_homogeneous(se3.to_homogeneous(p_c) @ se3.compose(T_ab, T_bc).T)
    assert np.abs(direct - via_h).max() < TOL


def test_interpolate_endpoints_and_midpoint():
    T0 = se3.se3_exp([1, 2, 3, 0.1, 0.2, 0.3])
    T1 = se3.se3_exp([-1, 0, 2, -0.5, 1.0, 0.2])
    assert np.abs(se3.interpolate(T0, T1, 0) - T0).max() < TOL
    assert np.abs(se3.interpolate(T0, T1, 1) - T1).max() < TOL
    mid = se3.interpolate(T0, T1, 0.5)
    assert np.abs(se3.inverse(T0) @ mid - se3.inverse(mid) @ T1).max() < TOL


def test_point_at_infinity():
    with pytest.raises(ValueError):
        se3.from_homogeneous([[1, 2, 0]])
