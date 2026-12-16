"""Least-squares tuyến tính, Levenberg-Marquardt và robust kernel (LAB-01-03)."""
import numpy as np


def solve_linear_lsq(A, b):
    """Nghiệm min ||Ax - b|| bằng QR (ổn định hơn normal equations)."""
    A, b = np.asarray(A, dtype=float), np.asarray(b, dtype=float)
    Q, R = np.linalg.qr(A)
    if np.min(np.abs(np.diag(R))) < 1e-12 * np.max(np.abs(np.diag(R))):
        raise np.linalg.LinAlgError("A không đủ hạng cột")
    return np.linalg.solve(R, Q.T @ b)


def numerical_jacobian(f, x, eps=1e-6):
    """Jacobian bằng sai phân trung tâm."""
    x = np.asarray(x, dtype=float)
    columns = []
    for i in range(x.size):
        step = eps * max(1.0, abs(x[i]))
        dx = np.zeros_like(x)
        dx[i] = step
        columns.append((np.asarray(f(x + dx)) - np.asarray(f(x - dx))) / (2 * step))
    return np.stack(columns, axis=-1)


def huber_weights(r, delta):
    """Trọng số IRLS của Huber: 1 khi |r| <= delta, delta/|r| khi lớn hơn."""
    a = np.abs(r)
    return np.where(a <= delta, 1.0, delta / np.maximum(a, 1e-300))


def cauchy_weights(r, c):
    """Trọng số IRLS của Cauchy: 1 / (1 + (r/c)^2)."""
    return 1.0 / (1.0 + (np.asarray(r) / c) ** 2)


def levenberg_marquardt(residual, jacobian, x0, weights=None, max_iters=200, tol=1e-12):
    """Tối thiểu hóa sum(residual(x)^2) bằng Levenberg-Marquardt.

    weights: hàm r -> trọng số (robust kernel, theo kiểu IRLS) hoặc None.
    Trả về (x, cov, iterations). cov = s^2 (J^T W J)^-1 là hiệp phương sai
    xấp xỉ tuyến tính của tham số, s^2 là phương sai residual ước lượng.
    """
    x = np.asarray(x0, dtype=float).copy()
    lam = 1e-3
    iterations = 0
    for iterations in range(1, max_iters + 1):
        r = residual(x)
        J = jacobian(x)
        w = np.ones_like(r) if weights is None else weights(r)
        g = J.T @ (w * r)
        H = J.T @ (w[:, None] * J)
        if np.linalg.norm(g, np.inf) < tol:
            break
        dx = np.linalg.solve(H + lam * np.diag(np.maximum(np.diag(H), 1e-12)), -g)
        r_new = residual(x + dx)
        # So sánh chi phí với cùng trọng số của vòng hiện tại
        if np.sum(w * r_new**2) < np.sum(w * r**2):
            x = x + dx
            lam = max(lam / 10, 1e-12)
            if np.linalg.norm(dx) < tol * (np.linalg.norm(x) + tol):
                break
        else:
            lam *= 10
            if lam > 1e12:
                break
    r = residual(x)
    J = jacobian(x)
    w = np.ones_like(r) if weights is None else weights(r)
    dof = max(r.size - x.size, 1)
    cov = np.sum(w * r**2) / dof * np.linalg.inv(J.T @ (w[:, None] * J))
    return x, cov, iterations


def exp_model(p, t):
    """y = a * exp(b * t) + c với p = (a, b, c)."""
    a, b, c = p
    return a * np.exp(b * t) + c


def exp_jacobian(p, t):
    """Jacobian giải tích (N, 3) của exp_model theo (a, b, c)."""
    a, b, _ = p
    e = np.exp(b * t)
    return np.column_stack([e, a * t * e, np.ones_like(t)])
