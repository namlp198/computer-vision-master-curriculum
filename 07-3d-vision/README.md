<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# M07 — 3D Computer Vision

## Bài học

| Bài | Chủ đề | Trạng thái |
|---|---|---|
| [7.1](lessons/7.1-depth-sensing.md) | Depth Sensing | khung |
| [7.2](lessons/7.2-stereo-vision.md) | Stereo Vision | khung |
| [7.3](lessons/7.3-point-cloud-processing.md) | Point Cloud Processing | khung |
| [7.4](lessons/7.4-learned-geometry.md) | Learned Geometry | khung |
| [7.5](lessons/7.5-3d-object-perception.md) | 3D Object Perception | khung |
| [7.6](lessons/7.6-3d-reconstruction.md) | 3D Reconstruction | khung |

## Lab

| Lab | Đề bài | Trạng thái |
|---|---|---|
| [LAB-07-01](labs/LAB-07-01.md) | Chuyển depth image thành point cloud, có xử lý invalid depth. | khung |
| [LAB-07-02](labs/LAB-07-02.md) | Xây dựng stereo depth demo; vẽ đường sai số độ sâu đo được so với công thức lý thuyết. | khung |
| [LAB-07-03](labs/LAB-07-03.md) | Lọc, phân đoạn mặt sàn và cluster vật cản trong point cloud. | khung |
| [LAB-07-04](labs/LAB-07-04.md) | Thực hiện ICP registration giữa hai lần quét. | khung |
| [LAB-07-05](labs/LAB-07-05.md) | So sánh ORB với SuperPoint+LightGlue trên một chuỗi ảnh có thay đổi ánh sáng. | khung |
| [LAB-07-06](labs/LAB-07-06.md) | Chạy một 3D detector trên KITTI (tập con). | khung |
| [LAB-07-07](labs/LAB-07-07.md) | Tích hợp toàn bộ dưới dạng ROS 2 node (khung từ M06). | khung |

## Đề cương (trích giáo trình)


**Mục tiêu:** Hiểu và xử lý dữ liệu không gian 3D, nền tảng cho robot navigation, localization và manipulation.

**Tầng:** Core · **Thời lượng:** ~120 giờ · **Cấp độ:** L3 · **Tiên quyết:** M01, M03, M06

## 7.1. Depth Sensing
- Stereo, structured light, Time-of-Flight.
- Active IR và passive stereo.
- Depth noise và invalid depth.
- Depth-to-point-cloud conversion.
- Depth alignment (depth ↔ color).
- Range limitations và material effects (kính, bề mặt đen, phản xạ).

## 7.2. Stereo Vision
- Stereo geometry, epipolar constraint (→ áp dụng §1.4).
- Rectification (→ dùng stereo calibration §3.4).
- Disparity map, cost matching.
- Semi-global matching.
- Triangulation.
- Depth error theo khoảng cách: σ_Z ≈ Z²·σ_d / (f·B).
- **Learned stereo** và **monocular depth foundation model**: ưu/nhược so với SGM, chi phí tính toán, khả năng tổng quát hoá.

## 7.3. Point Cloud Processing
- Point cloud representation, coordinate frames.
- Filtering: voxel, pass-through, statistical outlier, radius outlier.
- Downsampling.
- Normal estimation.
- Segmentation; plane fitting/RANSAC (→ áp dụng §1.2).
- Clustering (Euclidean, DBSCAN).
- Registration: ICP và variants (point-to-plane, GICP); global registration (FPFH + RANSAC).

## 7.4. Learned Geometry
- Learned keypoints và matching (SuperPoint, LightGlue) so với ORB/SIFT.
- Learned optical flow (RAFT) so với Lucas-Kanade/Farnebäck.
- Khi nào nên dùng learned, khi nào nên giữ phương pháp hình học cổ điển.

## 7.5. 3D Object Perception
- 3D bounding boxes.
- Point-based networks (PointNet/PointNet++).
- Voxel-based và pillar-based representations (VoxelNet, PointPillars).
- Multi-view representations.
- 3D detection metrics (3D IoU, AP).
- 3D tracking concepts.

## 7.6. 3D Reconstruction
- Structure from Motion (COLMAP) ở mức sử dụng.
- TSDF fusion.
- [E] Neural reconstruction: NeRF, 3D Gaussian Splatting — dùng cho digital twin, mô phỏng, tạo dữ liệu.

> VO/VIO/SLAM và camera–LiDAR fusion: → Module 08.

**Thực hành bắt buộc**
- Chuyển depth image thành point cloud, có xử lý invalid depth.
- Xây dựng stereo depth demo; vẽ đường sai số độ sâu đo được so với công thức lý thuyết.
- Lọc, phân đoạn mặt sàn và cluster vật cản trong point cloud.
- Thực hiện ICP registration giữa hai lần quét.
- So sánh ORB với SuperPoint+LightGlue trên một chuỗi ảnh có thay đổi ánh sáng.
- Chạy một 3D detector trên KITTI (tập con).
- Tích hợp toàn bộ dưới dạng ROS 2 node (khung từ M06).

**Deliverable:** 3D Perception Pipeline (ROS 2) có visualization và benchmark.

**Exit criteria**
- [ ] Đường sai số độ sâu stereo đo thực tế nằm trong khoảng ±50% so với dự đoán lý thuyết; nếu lệch hơn, có phân tích nguyên nhân.
- [ ] ICP đạt RMSE và sai số pose được báo cáo trên cặp quét có ground truth (hoặc dữ liệu tổng hợp); có phân tích trường hợp hội tụ sai.
- [ ] Phân đoạn mặt sàn đúng trên ≥ 95% khung hình của một rosbag thử nghiệm.
- [ ] Báo cáo so sánh feature cổ điển và learned có số liệu: tỉ lệ inlier, thời gian chạy.
- [ ] 3D detector báo cáo AP trên tập con KITTI theo đúng protocol.

**Tài liệu tham khảo**
- Hartley & Zisserman – *Multiple View Geometry*, chương 9–12.
- H. Hirschmüller – *Stereo Processing by Semiglobal Matching and Mutual Information* (2008).
- Qi et al. – PointNet (2017); Lang et al. – PointPillars (2019).
- DeTone et al. – SuperPoint (2018); Lindenberger et al. – LightGlue (2023); Teed & Deng – RAFT (2020).
- Mildenhall et al. – NeRF (2020); Kerbl et al. – 3D Gaussian Splatting (2023).
- Tài liệu Open3D, PCL, COLMAP.
