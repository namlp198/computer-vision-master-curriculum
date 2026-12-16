import numpy as np
import pytest

import camera as cam
from lsq import numerical_jacobian
from se3 import se3_exp, transform_points

K = np.array([[900.0, 0, 640], [0, 905.0, 360], [0, 0, 1]])
DIST = (-0.28, 0.07, 0.001, -0.0008, -0.01)


def points(seed=4, n=500):
    rng = np.random.default_rng(seed)
    return np.column_stack([rng.uniform(-1.5, 1.5, n), rng.uniform(-1, 1, n), rng.uniform(3, 8, n)])


@pytest.mark.parametrize("dist", [cam.NO_DISTORTION, DIST])
def test_matches_opencv(dist):
    cv2 = pytest.importorskip("cv2")
    T = se3_exp([0.1, -0.2, 0.3, 0.05, -0.1, 0.2])
    ours = cam.project(points(), K, dist, T)
    rvec, _ = cv2.Rodrigues(T[:3, :3])
    theirs, _ = cv2.projectPoints(points(), rvec, T[:3, 3], K, np.array(dist))
    assert np.abs(ours - theirs.reshape(-1, 2)).max() < 1e-6


def test_back_project_round_trip():
    P = points()
    recovered = cam.back_project(cam.project(P, K, DIST), P[:, 2], K, DIST)
    assert np.abs(recovered - P).max() < 1e-6


@pytest.mark.parametrize("point", points(n=10))
def test_jacobian(point):
    numeric = numerical_jacobian(lambda p: cam.project(p, K, DIST)[0], point)
    analytic = cam.projection_jacobian(point, K, DIST)
    assert np.linalg.norm(analytic - numeric) / np.linalg.norm(numeric) < 1e-5


def test_behind_camera():
    with pytest.raises(ValueError):
        cam.project([[0, 0, -1.0]], K)


def test_triangulate():
    T_c2_c1 = se3_exp([-0.2, 0, 0, 0, 0.02, 0])
    X = np.array([0.4, -0.3, 4.0])
    P1 = K @ np.eye(4)[:3]
    P2 = K @ T_c2_c1[:3]
    x1 = cam.project(X, K)[0]
    x2 = cam.project(transform_points(T_c2_c1, X), K)[0]
    assert np.abs(cam.triangulate(P1, P2, x1, x2) - X).max() < 1e-8
