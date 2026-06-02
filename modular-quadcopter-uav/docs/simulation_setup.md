# Simulation Setup Guide

## Environment

| Tool | Version | Notes |
|---|---|---|
| Ubuntu | 22.04 LTS | Required for PX4 |
| Python | 3.10–3.12 | 3.12 tested |
| PX4-Autopilot | main (2024) | Cloned from GitHub |
| Gazebo | Garden | gz-sim8 |
| ROS2 | Humble | Optional but recommended |
| MAVSDK | 1.4.x | For companion scripts |

---

## Step-by-Step Installation

### 1. System Dependencies

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y git cmake python3-pip python3-venv \
  ninja-build exiftool astyle gcc-arm-none-eabi \
  libgstreamer1.0-dev gstreamer1.0-plugins-bad
```

### 2. Python Dependencies (CRITICAL ORDER)

```bash
# Pin empy FIRST — newer versions break PX4 Jinja templates
pip install empy==3.3.4

# Then install remaining deps
pip install kconfiglib jsonschema jinja2 pyros-genmsg packaging \
  toml numpy pandas matplotlib
```

> ⚠️ **Do NOT run `pip install empy` without the version pin.**  
> empy 4.x changed its API and causes `AttributeError: module 'em' has no attribute 'BUFFERED_OPT'` during PX4 build.

### 3. Clone PX4

```bash
git clone https://github.com/PX4/PX4-Autopilot.git --recursive
cd PX4-Autopilot
bash ./Tools/setup/ubuntu.sh
```

### 4. Clone This Repository

```bash
git clone https://github.com/YOUR_USERNAME/modular-quadcopter-uav.git
```

### 5. Copy Custom SDF Model

```bash
cp -r modular-quadcopter-uav/simulation/gazebo/models/* \
  PX4-Autopilot/Tools/simulation/gz/models/
```

### 6. Run Simulation

```bash
# Basic X500 quad (baseline)
cd PX4-Autopilot
make px4_sitl gz_x500

# With custom modular model (after adding SDF)
make px4_sitl gz_modular_quad
```

---

## Connecting QGroundControl

1. Download QGC: https://qgroundcontrol.com/
2. PX4 SITL auto-broadcasts on UDP 14550
3. QGC auto-connects — no manual config needed
4. Load mission from `simulation/missions/hover_reconfigure_test.plan`

---

## Companion Script

The adaptive arm controller runs as a MAVSDK companion:

```bash
cd firmware/src
pip install mavsdk
python3 adaptive_arm_controller.py --connection udp://:14540
```

The script listens for custom MAVLink commands to trigger arm extension/retraction and updates PX4 inertia parameters via the parameter server.

---

## Known Issues

| Issue | Fix |
|---|---|
| `em.BUFFERED_OPT` AttributeError | Downgrade empy: `pip install empy==3.3.4` |
| Gazebo model not found | Check SDF copied to correct models directory |
| SITL crash on arm | Increase VM memory to 8GB+ |
| QGC no telemetry | Check firewall, UDP 14550 must be open |
