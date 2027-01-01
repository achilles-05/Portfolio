# Robotic Arm Motion Planner and Operator Interface

Remotely operated and automated equipment, from rock breakers on a mine to pipe handlers on a rig, relies on turning an operator's target into safe joint movements. This simulator does that for a two-joint robotic arm, with reach limits, obstacle avoidance and collision detection.

**`Robotics` `Inverse Kinematics` `Motion Planning` `Obstacle Avoidance` `Operator HMI` `Python`**

> 🥈 **1st Runner-Up with a perfect 100/100 score - AI Student of the Year Hackathon 2025**

## Objective
Simulate inverse kinematics and motion planning for a 2-DOF robotic arm, driven from an operator screen.

## Details
- Implemented inverse kinematics in Python (900+ lines) with multi-path planning, obstacle avoidance, collision detection and automatic re-planning.
- Built an operator screen that turns a chosen target into animated joint movements, with live joint angles and distance to target.
- Runs several algorithms in parallel in the backend to keep the movement smooth.

## Tools Used
Python, NumPy, Matplotlib

## Results
![gui](gui.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `DemoVideo_IKsimulator.mp4` | Demo video of the simulator running |
| `gui.png` | Screenshot of the GUI |

[Back to main portfolio](../README.md)
