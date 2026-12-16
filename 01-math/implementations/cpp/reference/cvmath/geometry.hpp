// Lời giải tham khảo phần C++ (LAB-01-01, 01-02, 01-05).
#pragma once

#include <Eigen/Dense>
#include <sophus/se3.hpp>
#include <stdexcept>

namespace cvmath {

// Vector quay (rad) -> quaternion đơn vị.
inline Eigen::Quaterniond quatFromRotationVector(const Eigen::Vector3d& w) {
  return Sophus::SO3d::exp(w).unit_quaternion();
}

// T_ab từ vector quay và vector tịnh tiến.
inline Sophus::SE3d makePose(const Eigen::Vector3d& rotation_vector,
                             const Eigen::Vector3d& translation) {
  return Sophus::SE3d(Sophus::SO3d::exp(rotation_vector), translation);
}

// Nội suy trên manifold: T0 * exp(alpha * log(T0^-1 T1)).
inline Sophus::SE3d interpolate(const Sophus::SE3d& T0, const Sophus::SE3d& T1, double alpha) {
  return T0 * Sophus::SE3d::exp(alpha * (T0.inverse() * T1).log());
}

struct Camera {
  double fx, fy, cx, cy;
  double k1, k2, p1, p2, k3;  // thứ tự giống OpenCV

  Eigen::Vector2d project(const Eigen::Vector3d& p) const {
    if (p.z() <= 0.0) {
      throw std::domain_error("diem nam sau camera");
    }
    const double x = p.x() / p.z();
    const double y = p.y() / p.z();
    const double r2 = x * x + y * y;
    const double radial = 1.0 + r2 * (k1 + r2 * (k2 + r2 * k3));
    const double xd = x * radial + 2.0 * p1 * x * y + p2 * (r2 + 2.0 * x * x);
    const double yd = y * radial + p1 * (r2 + 2.0 * y * y) + 2.0 * p2 * x * y;
    return {fx * xd + cx, fy * yd + cy};
  }
};

}  // namespace cvmath
