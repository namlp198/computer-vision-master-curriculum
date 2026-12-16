#include <cvmath/geometry.hpp>
#include <gtest/gtest.h>

#include <cmath>

using cvmath::Camera;

namespace {
constexpr double kTol = 1e-9;
}

TEST(Rotation, QuaternionMatrixRoundTrip) {
  const double pi = std::acos(-1.0);
  const Eigen::Vector3d axis = Eigen::Vector3d(1, -2, 3).normalized();
  for (double angle : {0.0, 1e-9, 0.5, 2.0, pi - 1e-7, pi}) {
    const Eigen::Quaterniond q = cvmath::quatFromRotationVector(axis * angle);
    const Eigen::Matrix3d R = q.toRotationMatrix();
    EXPECT_NEAR(q.norm(), 1.0, kTol);
    EXPECT_LT((R - Eigen::AngleAxisd(angle, axis).toRotationMatrix()).cwiseAbs().maxCoeff(), kTol);
    EXPECT_LT((Eigen::Quaterniond(R).toRotationMatrix() - R).cwiseAbs().maxCoeff(), kTol);
  }
}

TEST(Pose, InverseAndInterpolation) {
  const Sophus::SE3d T0 = cvmath::makePose({0.1, 0.2, 0.3}, {1, 2, 3});
  const Sophus::SE3d T1 = cvmath::makePose({-0.5, 1.0, 0.2}, {-1, 0, 2});
  EXPECT_LT(((T0 * T0.inverse()).matrix() - Eigen::Matrix4d::Identity()).cwiseAbs().maxCoeff(), kTol);
  EXPECT_LT((cvmath::interpolate(T0, T1, 0.0).matrix() - T0.matrix()).cwiseAbs().maxCoeff(), kTol);
  EXPECT_LT((cvmath::interpolate(T0, T1, 1.0).matrix() - T1.matrix()).cwiseAbs().maxCoeff(), kTol);
}

// Giá trị đối chiếu sinh từ lời giải Python (đã khớp cv2.projectPoints).
TEST(CameraModel, MatchesPythonReference) {
  const Camera cam{900, 905, 640, 360, -0.28, 0.07, 0.001, -0.0008, -0.01};
  Sophus::Vector6d xi;
  xi << 0.1, -0.2, 0.3, 0.05, -0.1, 0.2;
  const Eigen::Vector2d uv = cam.project(Sophus::SE3d::exp(xi) * Eigen::Vector3d(0.5, -0.4, 4.0));
  EXPECT_NEAR(uv.x(), 701.178861617036, 1e-6);
  EXPECT_NEAR(uv.y(), 208.512754266108, 1e-6);
  EXPECT_THROW(cam.project({0, 0, -1}), std::domain_error);
}
