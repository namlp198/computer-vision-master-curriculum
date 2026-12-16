import numpy as np
import pytest

import lsq

T = np.linspace(0, 2, 100)
TRUE = np.array([2.0, -1.3, 0.5])
SIGMA = 0.02


def data(seed, outlier_fraction=0.0):
    rng = np.random.default_rng(seed)
    y = lsq.exp_model(TRUE, T) + rng.normal(0, SIGMA, T.size)
    n = int(outlier_fraction * T.size)
    y[rng.choice(T.size, n, replace=False)] += rng.uniform(0.5, 1.5, n)
    return y


def fit(y, **kw):
    return lsq.levenberg_marquardt(
        lambda p: lsq.exp_model(p, T) - y, lambda p: lsq.exp_jacobian(p, T), [1.0, 0.0, 0.0], **kw)


def test_linear_lsq():
    rng = np.random.default_rng(0)
    A, b = rng.normal(size=(50, 4)), rng.normal(size=50)
    assert np.allclose(lsq.solve_linear_lsq(A, b), np.linalg.lstsq(A, b, rcond=None)[0])
    with pytest.raises(np.linalg.LinAlgError):
        lsq.solve_linear_lsq(np.ones((5, 2)), np.ones(5))


@pytest.mark.parametrize("p", [TRUE, [0.3, 0.8, -2.0], [5.0, -3.0, 1.0]])
def test_analytic_jacobian(p):
    numeric = lsq.numerical_jacobian(lambda q: lsq.exp_model(q, T), p)
    analytic = lsq.exp_jacobian(p, T)
    assert np.linalg.norm(analytic - numeric) / np.linalg.norm(numeric) < 1e-5


def test_lm_recovers_parameters_within_3_sigma():
    inside = []
    for seed in range(20):
        x, cov, _ = fit(data(seed))
        inside += list(np.abs(x - TRUE) < 3 * np.sqrt(np.diag(cov)))
    # 3 sigma phủ khoảng 99.7%; chừa biên cho 60 phép so sánh
    assert np.mean(inside) >= 0.95


def test_robust_kernel_beats_plain_least_squares():
    y = data(3, outlier_fraction=0.2)
    plain, _, _ = fit(y)
    robust, _, _ = fit(y, weights=lambda r: lsq.cauchy_weights(r, 2 * SIGMA))
    assert np.linalg.norm(robust - TRUE) < 0.1
    assert np.linalg.norm(robust - TRUE) < 0.3 * np.linalg.norm(plain - TRUE)


def test_kernel_weights():
    r = np.array([0.0, 1.0, -4.0])
    assert np.allclose(lsq.huber_weights(r, 2.0), [1, 1, 0.5])
    assert np.allclose(lsq.cauchy_weights(r, 1.0), [1, 0.5, 1 / 17])
