<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M06 — ROS 2 for Perception

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [6.1](lessons/6.1-ros-2-fundamentals.md) | ROS 2 Fundamentals | khung |
| [6.2](lessons/6.2-sensor-interfaces.md) | Sensor Interfaces | khung |
| [6.3](lessons/6.3-perception-nodes.md) | Perception Nodes | khung |
| [6.4](lessons/6.4-debugging-va-tooling.md) | Debugging và Tooling | khung |
| [6.5](lessons/6.5-gazebo-nhap-mon.md) | Gazebo nhập môn | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-06-01](labs/LAB-06-01.md) | Viết ROS 2 camera subscriber và perception node bằng cả Python và C++. | khung |
| [LAB-06-02](labs/LAB-06-02.md) | Publish detection (vision_msgs) và point cloud. | khung |
| [LAB-06-03](labs/LAB-06-03.md) | Visualize trong RViz2/Foxglove. | khung |
| [LAB-06-04](labs/LAB-06-04.md) | Replay rosbag và chạy regression test tự động trong CI. | khung |
| [LAB-06-05](labs/LAB-06-05.md) | So sánh latency giữa node riêng lẻ và composable node (intra-process). | khung |
| [LAB-06-06](labs/LAB-06-06.md) | Dựng robot có camera trong Gazebo, chạy perception node trên dữ liệu mô phỏng. | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Nắm ROS 2 đủ sâu để mọi module robotics phía sau được xây dựng trực tiếp trên ROS 2. Module này học **trước** 3D/Robotics để tránh tình trạng deliverable yêu cầu ROS 2 nhưng chưa học.

**Tầng:** Core · **Thời lượng:** ~50 giờ · **Cấp độ:** L2–L3 · **Tiên quyết:** T1.1, Python và C++ cơ bản

## 6.1. ROS 2 Fundamentals
- Nodes, topics, services, actions.
- Parameters, launch files.
- Executors, callback groups.
- QoS (reliability, durability, history, depth) và hệ quả với dữ liệu camera.
- Composition và intra-process communication.
- Lifecycle nodes.
- tf2: frames, static/dynamic transforms, lookup theo thời gian.

## 6.2. Sensor Interfaces
- sensor_msgs/Image, CameraInfo, PointCloud2, Imu, LaserScan, NavSatFix.
- image_transport, compressed image transport.
- Camera driver integration.
- Timestamp handling: header stamp, thời điểm chụp và thời điểm nhận.
- message_filters (exact/approximate time sync).

## 6.3. Perception Nodes
- Kiến trúc node: acquisition → preprocessing → inference → tracking → output.
- Message contracts (vision_msgs, custom messages).
- Diagnostics (diagnostic_updater).
- QoS selection cho từng loại topic.

## 6.4. Debugging và Tooling
- rosbag2 recording/replay.
- RViz2, Foxglove.
- Topic rate, latency, `ros2 topic hz/delay`.
- TF debugging (view_frames, tf2_echo).
- [E] ros2_tracing cho phân tích latency.

## 6.5. Gazebo nhập môn
- World, model, robot mô tả bằng URDF/SDF.
- Gắn camera, depth, LiDAR, IMU mô phỏng; bridge sang ROS 2 (ros_gz).
- Sim time (`use_sim_time`), ghi rosbag2 từ mô phỏng.
- Phạm vi: đủ để chạy M07–M09 và Capstone A v0; synthetic data và sim-to-real học ở M13.

**Thực hành bắt buộc**
- Viết ROS 2 camera subscriber và perception node bằng cả Python và C++.
- Publish detection (vision_msgs) và point cloud.
- Visualize trong RViz2/Foxglove.
- Replay rosbag và chạy regression test tự động trong CI.
- So sánh latency giữa node riêng lẻ và composable node (intra-process).
- Dựng robot có camera trong Gazebo, chạy perception node trên dữ liệu mô phỏng.

**Deliverable:** ROS 2 Perception Skeleton: package có launch, config, lifecycle, diagnostics và test — làm khung cho M07–M09 và Capstone A.

**Exit criteria**
- [ ] Node Python và C++ cùng chạy được với một launch file, tham số hoá qua YAML.
- [ ] Regression test replay rosbag chạy được trong CI, so sánh output với golden output.
- [ ] Có bảng latency từng topic (p50/p95) và giải thích lựa chọn QoS.
- [ ] Composable node giảm latency/CPU so với node riêng lẻ, có số liệu.

**Tài liệu tham khảo**
- ROS 2 documentation (bản LTS đang dùng); Nav2 documentation.
- F. M. Rico – *A Concise Introduction to Robot Programming with ROS2*.
- REP 103 (đơn vị và quy ước toạ độ), REP 105 (frames cho mobile robot).
