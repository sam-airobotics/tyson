# Tyson — Hybrid Charging Robot

Tyson is a four-wheel differential-drive mobile robot. This repository contains its
ROS 2 description (URDF/Xacro, meshes and RViz config), Gazebo simulation setup, and
`ros2_control` configuration.

# Features:
## Universal Self Charging
<p align="center">
<img width="651" height="548" alt="Power Socket Detection" src="https://github.com/user-attachments/assets/c742e3ad-99b2-4f31-9f3b-b2ce82c3836e" />
</p>

# Tyson in Simulation
<p align="center">
<table align="center">
  <tr>
    <td align="center"><img src="assets/tyson/1.jpeg" width="400" alt="Tyson — view 1"/><br/>View 1</td>
    <td align="center"><img src="assets/tyson/2.jpeg" width="400" alt="Tyson — view 2"/><br/>View 2</td>
  </tr>
  <tr>
    <td align="center"><img src="assets/tyson/3.jpeg" width="400" alt="Tyson — view 3"/><br/>View 3</td>
    <td align="center"><img src="assets/tyson/4.jpeg" width="400" alt="Tyson — view 4"/><br/>View 4</td>
  </tr>
</table>

</p>
<p align="center">
  <img src="assets/tyson/tyson_rviz.jpeg" width="820" alt="Tyson visualized in RViz"/><br/>
  <em>Tyson visualized in RViz</em>
</p>

## Overview

Tyson is built around a single central chassis (`base_link`) carried by two front and
two rear wheels. The left and right wheel pairs are driven as a differential drive,
so the robot can drive forward/backward and turn in place.

- **Kinematics:** four-wheel differential drive
- **Drive joints:** `fwl_joint`, `bwl_joint` (left) and `fwr_joint`, `bwr_joint` (right)
- **Frames:** `odom` → `base_footprint` → `base_link` → wheels
- **Visuals:** STL meshes for the chassis and each wheel
- **Simulation:** Gazebo (gz-sim) with the `DiffDrive` and `JointStatePublisher` systems

## Specifications

| Parameter            | Value                                  |
| -------------------- | -------------------------------------- |
| Chassis mass         | 8.253 kg                               |
| Wheel mass           | 0.127 kg each (~8.76 kg total)         |
| Wheel radius         | 0.055 m                                |
| Wheel separation     | 0.3422 m                               |
| Max linear velocity  | 1.0 m/s                                |
| Max angular velocity | 2.0 rad/s                              |
| Max linear accel     | 1.0 m/s²                               |
| Max angular accel    | 2.0 rad/s²                             |
| Chassis dimensions   | ~0.56 × 0.30 × 0.21 m (mesh/collision) |

## Repository layout

```text
tyson/
├── assets/tyson/              # Photos and RViz render of the robot
└── ros2_ws/
    └── src/tyson_description/
        ├── urdf/              # tyson.xacro (+ joints, gazebo, materials, ros2_control)
        ├── meshes/            # STL meshes (chassis + 4 wheels)
        ├── launch/            # display, gazebo, sim, controllers
        ├── config/            # controllers, ros2_control, bridge, GUI, RViz
        ├── rviz/              # RViz display configuration
        └── worlds/            # Gazebo world (empty.sdf)
```

## Requirements

- ROS 2 (tested with the Gazebo `gz-sim` / `ros_gz` stack)
- `colcon`
- Packages: `ros_gz_sim`, `ros_gz_bridge`, `gz_ros2_control`, `robot_state_publisher`,
  `joint_state_publisher`, `joint_state_broadcaster`, `diff_drive_controller`, `rviz2`,
  `xacro`, `urdf` (see `ros2_ws/src/tyson_description/package.xml` for the full list)

## Build

From the repository root:

```bash
cd ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## Run

**Visualize the model in RViz:**

```bash
ros2 launch tyson_description display.launch.py
```

**Spawn the robot in Gazebo:**

```bash
ros2 launch tyson_description gazebo.launch.py
# or the wrapper:
ros2 launch tyson_description sim.launch.py
```

**Start the controllers** (in a separate, sourced terminal):

```bash
ros2 launch tyson_description controllers.launch.py
```

Drive the robot by publishing to `/cmd_vel`, e.g.:

```bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.5}, angular: {z: 0.0}}" -r 10
```

## Topics & interfaces

| Topic                | Type                          | Direction | Notes                          |
| -------------------- | ----------------------------- | --------- | ------------------------------ |
| `/cmd_vel`           | `geometry_msgs/msg/Twist`     | ROS → GZ  | Velocity command               |
| `/odom`              | `nav_msgs/msg/Odometry`       | GZ → ROS  | Wheel odometry                 |
| `/clock`             | `rosgraph_msgs/msg/Clock`     | GZ → ROS  | Simulation clock               |
| `/joint_states`      | `sensor_msgs/msg/JointState`  | —         | Wheel joint states             |
| `/scan`              | `sensor_msgs/msg/LaserScan`   | GZ → ROS  | Laser scan (bridge configured) |
| `/camera/image_raw`  | `sensor_msgs/msg/Image`       | GZ → ROS  | Camera (bridge configured)     |
| `/imu`               | `sensor_msgs/msg/Imu`         | GZ → ROS  | IMU (bridge configured)        |

The `diff_drive_controller` uses `base_footprint` as the base frame and `odom` as the
odometry frame, with a 50 Hz publish rate.

## Robot description

- `urdf/tyson.xacro` — main model: `base_footprint`, `base_link`, and the four wheel
  links, including inertials, visuals and collisions.
- `urdf/joints.xacro` — continuous wheel joints.
- `urdf/gazebo.xacro` — Gazebo materials, friction, and `DiffDrive` /
  `JointStatePublisher` plugins.
- `urdf/materials.xacro` — White/Black material definitions.
- `urdf/ros2_control.xacro` — `ros2_control` hardware and joint interfaces.
- `urdf/tyson.urdf` — flattened URDF export of the model.
- `config/` — controller, bridge and GUI/RViz configuration.

## License

Apache-2.0
