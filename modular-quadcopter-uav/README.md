# Modular Quadcopter UAV

> **Adaptive Modular Quadrotor — Research Platform**
> Paper accepted at ICNWC 2026 | SSN College of Engineering, Kalavakkam

[![PX4](https://img.shields.io/badge/PX4-Autopilot-blue)](https://px4.io/)
[![ROS2](https://img.shields.io/badge/ROS2-Humble-green)](https://docs.ros.org/)
[![Gazebo](https://img.shields.io/badge/Gazebo-Garden-orange)](https://gazebosim.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Overview

This repository contains the simulation framework, firmware configurations, and hardware specifications for an **adaptive modular quadrotor UAV** capable of reconfiguring its arm geometry mid-flight to optimize for different mission profiles (hover efficiency, forward flight speed, wind resistance).

The platform was developed and simulated using **PX4 Autopilot** and **Gazebo**, with research presented at **ICNWC 2026**.

**Authors:** Praneeth · Devibala S · R. Ramaprabha  
**Institution:** Sri Sivasubramaniya Nadar College of Engineering, Kalavakkam

---

## Key Features

- 🔄 **Adaptive arm geometry** — motors can reposition along rails to change effective wheelbase
- 📐 **Dynamic CoM compensation** — real-time inertia tensor updates fed into PX4 EKF2
- 🧠 **PX4-based autonomy** — MAVLink/MAVSDK integration for mission planning
- 🔬 **Full Gazebo simulation** — custom SDF model with joint-actuated arm mounts
- 📊 **Flight data logging** — uLog → CSV pipeline for post-flight analysis

---

## Repository Structure

```
modular-quadcopter-uav/
├── simulation/
│   ├── gazebo/          # SDF world and model files
│   ├── px4_params/      # PX4 parameter files (.params)
│   └── launch/          # ROS2 launch files
├── firmware/
│   ├── src/             # Custom PX4 modules / companion scripts
│   └── include/         # Header files
├── hardware/
│   ├── CAD/             # Frame design references (STL/STEP)
│   └── BOM/             # Bill of Materials
├── docs/
│   ├── paper_abstract.md
│   ├── simulation_setup.md
│   └── results/
└── results/             # Flight log data, plots
```

---

## Simulation Setup

### Prerequisites

```bash
# Ubuntu 22.04 recommended
sudo apt install git python3-pip
pip install empy==3.3.4   # CRITICAL: newer versions break PX4 build
pip install kconfiglib jsonschema jinja2 pyros-genmsg packaging

# Install PX4
git clone https://github.com/PX4/PX4-Autopilot.git --recursive
cd PX4-Autopilot && bash ./Tools/setup/ubuntu.sh

# Install ROS2 Humble (follow official docs)
# Install Gazebo Garden
```

> ⚠️ **empy version is critical.** PX4 SITL breaks with empy > 3.3.4. Always pin to `empy==3.3.4`.

### Running the Simulation

```bash
# Terminal 1 — PX4 SITL with Gazebo
cd PX4-Autopilot
make px4_sitl gz_x500

# Terminal 2 — ROS2 bridge
ros2 run ros_gz_bridge parameter_bridge /clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock

# Terminal 3 — Companion script (arm modulation)
cd modular-quadcopter-uav/firmware/src
python3 adaptive_arm_controller.py
```

---

## Quadrotor Configuration

| Parameter | Value |
|---|---|
| Frame type | X-configuration quad |
| Arm length (min) | 180 mm |
| Arm length (max) | 280 mm |
| Motor | 2306 2400KV brushless |
| Propeller | 5045 tri-blade |
| FC | Cube Orange+ / TBS Lucid H7 |
| Battery | 4S 5000mAh LiPo |
| AUW (nominal) | ~1.8 kg |
| Hover throttle | ~42–48% (varies with arm extension) |

---

## PX4 Parameters (Key)

```
# Modular geometry compensation
EKF2_EV_DELAY     0
INS_ACCEL_FILTER  20
MC_ROLLRATE_P     0.15
MC_PITCHRATE_P    0.15
MC_YAW_MAX        100
SYS_AUTOSTART     4001   # Generic quad X
```

Full parameter file: [`simulation/px4_params/modular_quad.params`](simulation/px4_params/modular_quad.params)

---

## Research Paper

**Title:** *Adaptive Modular Quadrotor Simulation Using PX4 and Gazebo*  
**Conference:** ICNWC 2026  
**Abstract:** → [`docs/paper_abstract.md`](docs/paper_abstract.md)

---

## Hardware BOM (Prototype)

| Component | Spec | Source | Est. Cost (INR) |
|---|---|---|---|
| Frame (custom) | Carbon fibre rails + 3D-printed hubs | In-house | 2,500 |
| Motors (×4) | 2306 2400KV | RoboticsBD / Robu.in | 4,800 |
| ESC (×4) | 35A BLHeli_32 | Robu.in | 3,200 |
| Flight Controller | Cube Orange+ | UAVGarage | 18,000 |
| Servo (arm actuation ×4) | MG996R | Robu.in | 1,200 |
| Battery | 4S 5000mAh | Local | 3,500 |
| **Total** | | | **~₹33,200** |

---

## License

MIT License — see [LICENSE](LICENSE)

## Acknowledgements

Spartan Aero Club, SSN College of Engineering  
Guide: R. Ramaprabha
