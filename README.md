# PiDog Robotics – Source Code

## Project Overview

This folder contains Python programs for the SunFounder PiDog quadruped robotics project.

The programs cover robot movement, posture control, sensor interaction, camera-based tracking, sound, balance, and keyboard control.

The source code is organized into two categories: proposed individual programs and SunFounder-based example programs.

## 1. Individual PiDog Programs

These three programs were prepared as separate demonstrations of PiDog functions:

| File | Description |
|---|---|
| `robot_movement.py` | Basic robot movement and walking |
| `head_movement.py` | Head positioning and movement |
| `led_control.py` | LED lighting control |

## 2. SunFounder PiDog Starter Examples

The following programs are based on examples and tutorials published by SunFounder.

| File | Description |
|---|---|
| `1_wake_up.py` | Wake-up routine and robot movements |
| `3_patrol.py` | Patrol behavior and distance-based obstacle response |
| `4_response.py` | Sensor-based reactions and interaction |
| `5_rest.py` | Resting behavior and sound response |
| `6_be_picked_up.py` | Detects when the robot is lifted |
| `7_face_track.py` | Camera-based face detection and tracking |
| `8_pushup.py` | Push-up movement demonstration |
| `9_howling.py` | Howling and sound behavior |
| `10_balance.py` | Balance-aware movement and posture control |
| `11_keyboard_control_simplified.py` | Simplified keyboard control for robot actions |

**Attribution:** The SunFounder-based programs are starter examples or adaptations of the published tutorials. The simplified keyboard-control program is an adaptation, not the complete original SunFounder script.

## 3. Technologies and Components

- Python programming
- Raspberry Pi
- SunFounder PiDog robotics library
- Servo motors and actuator control
- Distance and touch sensors
- Camera and computer vision
- Inertial measurement unit (IMU)
- LED lighting
- Robot movement and posture control

## 4. Running the Programs

These programs are intended for the Raspberry Pi environment configured for the SunFounder PiDog.

Before running a program:

1. Make sure the PiDog hardware is assembled and calibrated.
2. Install the required PiDog libraries and dependencies.
3. Check that the required sensors, camera, and other components are connected.
4. Run the selected Python program from the Raspberry Pi terminal.

Example:

```bash
sudo python3 1_wake_up.py
```

For continuous programs, use `Ctrl+C` to stop execution.

The exact dependencies and commands may vary by program and installed PiDog library version.

## 5. Testing and Verification

The programs are included for project documentation and learning.

Hardware testing is required to verify that each program works correctly with the installed PiDog
