<!-- Tệp sinh bởi tools/build_repo.py từ CURRICULUM.md. Chỉnh ở CURRICULUM.md rồi chạy lại. -->

# Dataset

Chọn dataset theo đúng mục tiêu; không dùng một benchmark duy nhất để đại diện cho mọi điều kiện thực tế. **Luôn bổ sung dữ liệu tự thu** cho bài toán thật.

| Nhóm | Dataset | Dùng cho |
|---|---|---|
| 2D Vision | MNIST/Fashion-MNIST, CIFAR-10/100 | Nhập môn, M04 |
| | ImageNet, Open Images | Classification/recognition quy mô lớn |
| | COCO, Pascal VOC | Detection/segmentation, M05 |
| | MOT17/MOT20 | Tracking, §5.4 |
| Autonomous Driving | KITTI, nuScenes, Waymo Open, Argoverse 2 | 3D detection, tracking, M14 |
| | BDD100K, Cityscapes, Mapillary Vistas | Road segmentation, điều kiện đa dạng |
| Robotics & 3D | TUM RGB-D, EuRoC MAV, KITTI Odometry | VO/VIO/SLAM, M08 |
| | Hilti SLAM, Newer College | SLAM outdoor/công trường, LiDAR + camera + IMU |
| | ScanNet, SemanticKITTI | 3D scene understanding, M07, M12 |
| | Oxford RobotCar | Localization dài hạn, thay đổi mùa/thời tiết |
| 6D Pose | BOP (LineMOD, YCB-Video…) | §9.5, M15 |
| Human/Humanoid | COCO Keypoints, MPII, Human3.6M | Pose estimation |
| | FreiHAND, HO-3D | Hand pose, hand-object |
| | Ego4D, Open X-Embodiment | Egocentric perception, VLA |

**Công cụ annotation và inspection:** CVAT, Label Studio, FiftyOne, DVC.

**Lưu ý:** Luôn kiểm tra license, điều khoản sử dụng, quyền thương mại và điều kiện phân phối dữ liệu trước khi đưa dataset vào sản phẩm. Nhiều dataset ở trên **chỉ cho phép dùng phi thương mại**.
