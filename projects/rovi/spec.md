# Rovi

Rovi, short for Room View Bot, is an indoor robot for remote presence. It drives with four mecanum wheels on a Yahboom Rosmaster X3 Plus chassis.

| Part | Choice |
| --- | --- |
| Computer | Raspberry Pi 5 with Ubuntu 24 and ROS 2 Jazzy |
| Motors | Yahboom ROS control board over USB serial |
| Sensors | RPLidar A1, Astra Stereo S U3 depth camera, ELP stereo camera |
| Display | 3.5 inch ESP32-S3 touch display over USB serial |
| Power | 12 V battery for the motors, USB power bank for the computer |

Navigation with the lidar works on the robot and in simulation. Next on the published list is obstacle avoidance with the depth camera.

| To find | Look in |
| --- | --- |
| Software, start commands, sensor notes | `rovi_ros_ws`, `README.md` and `docs/` |
| Parts list, USB power, build stages | The [published article](https://homesmartmesh.github.io/robotics/rovi/) |
| Yahboom manuals, code and images | `C:\Projects\room_view_bot` |
| Other paths | [project.yaml](project.yaml) |
