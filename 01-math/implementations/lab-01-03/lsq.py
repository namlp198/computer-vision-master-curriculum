"""Least-squares tuyến tính, Levenberg-Marquardt và robust kernel (LAB-01-03)."""
import numpy as np


def solve_linear_lsq(A, b):
    """Nghiệm min ||Ax - b|| bằng QR (ổn định hơn normal equations)."""
    raise NotImplementedError("LAB-01-03: solve_linear_lsq")


def numerical_jacobian(f, x, eps=1e-6):
    """Jacobian bằng sai phân trung tâm."""
    raise NotImplementedError("LAB-01-03: numerical_jacobian")


def huber_weights(r, delta):
    """Trọng số IRLS của Huber: 1 khi |r| <= delta, delta/|r| khi lớn hơn."""
    raise NotImplementedError("LAB-01-03: huber_weights")


def cauchy_weights(r, c):
    """Trọng số IRLS của Cauchy: 1 / (1 + (r/c)^2)."""
    raise NotImplementedError("LAB-01-03: cauchy_weights")


def levenberg_marquardt(residual, jacobian, x0, weights=None, max_iters=200, tol=1e-12):
    """Tối thiểu hóa sum(residual(x)^2) bằng Levenberg-Marquardt.

    weights: hàm r -> trọng số (robust kernel, theo kiểu IRLS) hoặc None.
    Trả về (x, cov, iterations). cov = s^2 (J^T W J)^-1 là hiệp phương sai
    xấp xỉ tuyến tính của tham số, s^2 là phương sai residual ước lượng.
    """
    raise NotImplementedError("LAB-01-03: levenberg_marquardt")


def exp_model(p, t):
    """y = a * exp(b * t) + c với p = (a, b, c)."""
    a, b, c = p
    return a * np.exp(b * t) + c


def exp_jacobian(p, t):
    """Jacobian giải tích (N, 3) của exp_model theo (a, b, c)."""
    raise NotImplementedError("LAB-01-03: exp_jacobian")
