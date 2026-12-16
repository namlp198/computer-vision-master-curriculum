// Mã nền phần C++ (LAB-01-01, 01-02, 01-05): thay các dòng throw bằng cài đặt của bạn.
#pragma once

#include <Eigen/Dense>
#include <sophus/se3.hpp>
#include <stdexcept>

namespace cvmath {

// Vector quay (rad) -> quaternion đơn vị.
inline Eigen::Quaterniond quatFromRotationVector(const Eigen::Vector3d& w) {
  throw std::logic_error("LAB-01-01");
}

// T_ab từ vector quay và vector tịnh tiến.
inline Sophus::SE3d makePose(const Eigen::Vector3d& rotation_vector,
                             const Eigen::Vector3d& translation) {
  throw std::logic_error("LAB-01-02");
}

// Nội suy trên manifold: T0 * exp(alpha * log(T0^-1 T1)).
inline Sophus::SE3d interpolate(const Sophus::SE3d& T0, const Sophus::SE3d& T1, double alpha) {
  throw std::logic_error("LAB-01-02");
}

struct Camera {
  double fx, fy, cx, cy;
  double k1, k2, p1, p2, k3;  // thứ tự giống OpenCV

  Eigen::Vector2d project(const Eigen::Vector3d& p) const {
    throw std::logic_error("LAB-01-05");
  }
};

}  // namespace cvmath
