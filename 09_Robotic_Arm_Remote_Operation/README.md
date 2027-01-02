# Robotic Arm Motion Planner and Operator Interface

Teleremote and automated equipment, from rock breakers on a mine to robotic pipe handlers on a rig, depends on converting an operator's target into collision-free joint trajectories. This simulator resolves that problem for a 2-DOF planar manipulator, with reach limits, obstacle avoidance and collision detection.

**`Inverse Kinematics` `Motion Planning` `Collision Detection` `Obstacle Avoidance` `Operator HMI` `Python`**

> **1st Runner-Up with a perfect 100/100 score - AI Student of the Year Hackathon 2025**

## Objective
Simulate inverse kinematics and motion planning for a 2-DOF robotic manipulator, commanded from an operator HMI.

## Methodology
- Developed the inverse-kinematics solver and motion planner in Python (900+ lines), with multi-path planning, obstacle avoidance, collision detection and automatic re-planning.
- Engineered an operator HMI that converts a selected end-effector target into animated joint-space motion, with live joint angle and distance-to-target telemetry.
- Executes multiple algorithms concurrently in the backend to sustain smooth motion.

## Tools
Python, NumPy, Matplotlib

## Results
![gui](gui.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `DemoVideo_IKsimulator.mp4` | Demonstration of the simulator in operation |
| `gui.png` | Operator HMI |

[Back to main portfolio](../README.md)
