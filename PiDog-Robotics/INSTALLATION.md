
# PiDog Installation Guide

## Requirements

- Raspberry Pi
- Raspberry Pi OS
- Python 3
- SunFounder PiDog robot

## Install Dependencies

Open the Raspberry Pi terminal.

### 1. Install system packages

```bash
sudo apt install git python3-pip python3-setuptools python3-smbus
```

### 2. Install Robot HAT

```bash
cd ~/
git clone -b 2.5.x https://github.com/sunfounder/robot-hat.git --depth 1
cd robot-hat
sudo python3 install.py
```

### 3. Install Vilib

```bash
cd ~/
git clone https://github.com/sunfounder/vilib.git
cd vilib
sudo python3 install.py
```

### 4. Install PiDog

```bash
cd ~/
git clone https://github.com/sunfounder/pidog.git --depth 1
cd pidog
sudo pip3 install . --break
```

## Running the Project

After installation and hardware setup, navigate to the source code folder and run the selected Python program.

Example:

```bash
python3 robot_movement.py
```

**Important:** Calibrate the robot before operating it. Test movement programs in a clear area and follow the official SunFounder instructions.
