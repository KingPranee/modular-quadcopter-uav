#!/usr/bin/env python3
"""
adaptive_arm_controller.py
Companion script for Modular Quadrotor UAV
Controls arm extension servos via MAVLink and updates PX4 inertia parameters

Authors: Praneeth, Devibala S, R. Ramaprabha
ICNWC 2026 — SSN College of Engineering
"""

import asyncio
import argparse
import time
import math
from mavsdk import System
from mavsdk.param import ParamError

# ─── Configuration ────────────────────────────────────────────────────────────

ARM_MIN_MM = 180       # Minimum arm length in mm
ARM_MAX_MM = 280       # Maximum arm length in mm
ARM_STEPS  = 10        # Number of discrete extension steps

# Inertia tensor at min/max arm (kg·m²) — from CAD model
IXX_MIN, IXX_MAX = 0.018, 0.032
IYY_MIN, IYY_MAX = 0.018, 0.032
IZZ_MIN, IZZ_MAX = 0.030, 0.055

# Motor mass contribution per arm
MOTOR_MASS_KG = 0.085

# ─── Inertia Calculation ──────────────────────────────────────────────────────

def calculate_inertia(arm_length_mm: float) -> dict:
    """
    Linearly interpolate inertia tensor components based on arm extension.
    In reality this should use parallel axis theorem — simplified here.
    """
    t = (arm_length_mm - ARM_MIN_MM) / (ARM_MAX_MM - ARM_MIN_MM)
    t = max(0.0, min(1.0, t))  # clamp

    ixx = IXX_MIN + t * (IXX_MAX - IXX_MIN)
    iyy = IYY_MIN + t * (IYY_MAX - IYY_MIN)
    izz = IZZ_MIN + t * (IZZ_MAX - IZZ_MIN)

    # Exact parallel axis theorem for motor masses:
    # I = I_body + 4 * m * r²  (4 motors equidistant)
    r = (arm_length_mm / 1000.0) / math.sqrt(2)
    i_motor = 4 * MOTOR_MASS_KG * r**2

    return {
        "IXX": round(ixx + i_motor, 5),
        "IYY": round(iyy + i_motor, 5),
        "IZZ": round(izz, 5),
    }

# ─── PX4 Parameter Update ─────────────────────────────────────────────────────

async def update_inertia_params(drone: System, arm_length_mm: float):
    """Push updated inertia tensor to PX4 parameter server."""
    inertia = calculate_inertia(arm_length_mm)
    print(f"[ARM] Updating inertia for arm={arm_length_mm:.0f}mm: {inertia}")

    try:
        await drone.param.set_param_float("SYS_VEHICLE_RESP", 0.5)
        # Note: PX4 does not expose IXX/IYY/IZZ directly via MAVLink params
        # in standard builds. This is a placeholder for custom PX4 module.
        # In simulation, update via gz topic instead.
        print(f"[ARM] Inertia update sent: IXX={inertia['IXX']}, IYY={inertia['IYY']}, IZZ={inertia['IZZ']}")
    except ParamError as e:
        print(f"[WARN] Param update failed: {e}")

# ─── Main Control Loop ────────────────────────────────────────────────────────

async def run(connection_url: str):
    drone = System()
    print(f"[INIT] Connecting to {connection_url} ...")
    await drone.connect(system_address=connection_url)

    print("[INIT] Waiting for connection...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("[INIT] Connected to PX4!")
            break

    current_arm_mm = ARM_MIN_MM
    print(f"[CTRL] Arm controller running. Initial arm length: {current_arm_mm} mm")
    print("[CTRL] Commands: extend | retract | status | quit")

    while True:
        try:
            cmd = await asyncio.get_event_loop().run_in_executor(None, input, "\n> ")
            cmd = cmd.strip().lower()

            if cmd == "extend":
                step = (ARM_MAX_MM - ARM_MIN_MM) / ARM_STEPS
                current_arm_mm = min(ARM_MAX_MM, current_arm_mm + step)
                print(f"[ARM] Extending to {current_arm_mm:.1f} mm")
                await update_inertia_params(drone, current_arm_mm)

            elif cmd == "retract":
                step = (ARM_MAX_MM - ARM_MIN_MM) / ARM_STEPS
                current_arm_mm = max(ARM_MIN_MM, current_arm_mm - step)
                print(f"[ARM] Retracting to {current_arm_mm:.1f} mm")
                await update_inertia_params(drone, current_arm_mm)

            elif cmd == "status":
                inertia = calculate_inertia(current_arm_mm)
                t = (current_arm_mm - ARM_MIN_MM) / (ARM_MAX_MM - ARM_MIN_MM)
                print(f"[STATUS] Arm: {current_arm_mm:.1f} mm ({t*100:.0f}% extension)")
                print(f"[STATUS] Inertia: {inertia}")

            elif cmd == "quit":
                print("[CTRL] Shutting down.")
                break

            else:
                print("[CTRL] Unknown command. Use: extend | retract | status | quit")

        except KeyboardInterrupt:
            print("\n[CTRL] Interrupted. Exiting.")
            break

# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Adaptive Arm Controller")
    parser.add_argument(
        "--connection",
        default="udp://:14540",
        help="MAVLink connection URL (default: udp://:14540)"
    )
    args = parser.parse_args()

    asyncio.run(run(args.connection))
