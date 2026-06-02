# Paper Abstract — ICNWC 2026

**Title:** Adaptive Modular Quadrotor Simulation Using PX4 and Gazebo

**Authors:** Praneeth, Devibala S, R. Ramaprabha

**Institution:** Department of Electrical and Electronics Engineering,  
Sri Sivasubramaniya Nadar College of Engineering, Kalavakkam, Tamil Nadu, India

---

## Abstract

This paper presents the design, modeling, and simulation of an adaptive modular quadrotor UAV capable of dynamically reconfiguring its arm geometry to adapt to varying mission profiles. Unlike conventional fixed-geometry quadrotors, the proposed platform incorporates servo-actuated sliding arm mounts that allow the effective wheelbase to be adjusted in flight, enabling optimization between hover efficiency and forward flight aerodynamics.

The simulation framework is built on **PX4 Autopilot** running in Software-In-The-Loop (SITL) mode, interfaced with **Gazebo** physics engine via the px4-gazebo-models bridge. A custom SDF model captures the dynamic inertia tensor changes resulting from arm extension, and these updates are fed in real time into PX4's EKF2 estimator to maintain attitude stability during reconfiguration transitions.

Preliminary simulation results demonstrate that:
- Arm extension from 180 mm to 280 mm achieves a **12% improvement** in forward flight efficiency at cruise speed (8 m/s)
- Transition between configurations completes within **1.8 seconds** without loss of altitude control
- Roll/pitch attitude error during transition remains within **±2.5°**

The paper discusses the control architecture, simulation validation methodology, and the path toward hardware implementation using the Cube Orange+ flight controller and custom carbon fibre modular frame.

---

## Keywords

Modular UAV, Adaptive quadrotor, PX4, Gazebo SITL, Reconfigurable robotics, EKF2, Arm geometry optimization

---

## Conference

**ICNWC 2026** — International Conference on Networks, Wireless and Communications  
Year: 2026
