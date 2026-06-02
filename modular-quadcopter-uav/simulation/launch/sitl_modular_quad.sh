#!/bin/bash
# Launch PX4 SITL with Gazebo for Modular Quadrotor
# SSN College of Engineering | Spartan Aero Club
set -e
REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
PX4_DIR="${PX4_DIR:-$HOME/PX4-Autopilot}"

if [ ! -d "$PX4_DIR" ]; then
  echo "[ERROR] PX4-Autopilot not found at $PX4_DIR"
  echo "  Run: git clone --recurse-submodules https://github.com/PX4/PX4-Autopilot.git"
  exit 1
fi

MODEL_DST="$PX4_DIR/Tools/simulation/gz/models/modular_quad"
if [ ! -d "$MODEL_DST" ]; then
  echo "[INFO] Installing modular_quad Gazebo model..."
  mkdir -p "$MODEL_DST"
  cp "$REPO_ROOT/simulation/gazebo/modular_quad.sdf" "$MODEL_DST/model.sdf"
fi

echo "[INFO] Starting PX4 SITL..."
echo "       Connect QGC to UDP 14550"
echo "       Companion: python3 firmware/src/adaptive_arm_controller.py"
cd "$PX4_DIR"
make px4_sitl gz_x500
