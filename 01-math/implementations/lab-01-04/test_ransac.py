import numpy as np
import pytest

import ransac as rs


def scene(dim, seed, outlier_fraction=0.3, n=300, noise=0.01):
    """Điểm trên siêu phẳng n.p + d = 0 kèm outlier lệch về một phía."""
    rng = np.random.default_rng(seed)
    normal = np.array([0.3, -1.0, 0.5][:dim])
    normal /= np.linalg.norm(normal)
    d = 0.7
    points = rng.uniform(-5, 5, (n, dim))
    points -= np.outer(points @ normal + d, normal)
    points += np.outer(rng.normal(0, noise, n), normal)
    k = int(outlier_fraction * n)
    points[:k] += np.outer(rng.uniform(0.5, 4, k), normal)
    return points, np.append(normal, d)


def angle_deg(a, b):
    return np.degrees(np.arccos(min(1.0, abs(a[:-1] @ b[:-1]))))


@pytest.mark.parametrize("dim", [2, 3])
def test_ransac_beats_least_squares_with_30_percent_outliers(dim):
    for seed in range(10):
        points, truth = scene(dim, seed)
        model, mask = rs.ransac(points, threshold=0.03, rng=np.random.default_rng(seed))
        model = model * np.sign(model[:-1] @ truth[:-1])
        assert angle_deg(model, truth) < 0.5
        assert abs(model[-1] - truth[-1]) < 0.02
        assert mask[:90].sum() == 0 and mask[90:].mean() > 0.97
        plain = rs.fit_hyperplane(points)
        plain = plain * np.sign(plain[:-1] @ truth[:-1])
        assert abs(plain[-1] - truth[-1]) > 10 * abs(model[-1] - truth[-1])


def test_required_iterations():
    assert rs.required_iterations(0.7, 2, 0.99) == 7
    assert rs.required_iterations(0.5, 3, 0.99) == 35
    assert rs.required_iterations(1.0, 3, 0.99) == 1
    assert rs.required_iterations(0.0, 3, 0.99) == np.inf


def test_degenerate_input():
    with pytest.raises(ValueError):
        rs.ransac(np.zeros((1, 2)), 0.1)
    with pytest.raises(ValueError):
        rs.ransac(np.ones((10, 2)), 0.1, max_iters=20)
    with pytest.raises(ValueError):
        rs.fit_hyperplane(np.array([[0, 0, 0], [1, 1, 1], [2, 2, 2]]))
