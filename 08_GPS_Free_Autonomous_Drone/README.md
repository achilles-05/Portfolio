# GPS-Denied Autonomous Inspection Drone (Simulation)

Satellite positioning does not penetrate underground workings, stopes or enclosed tanks, so autonomous inspection depends entirely on onboard perception. This simulated quadrotor navigates solely by downward-facing camera and recovers autonomously from line loss, addressing the core control problem behind robotic inspection in confined spaces.

**`Autonomous Navigation` `Machine Vision` `PID Control` `Finite State Machine` `Simulink` `Stateflow`**

> **Qualified for the National Round - MATLAB Minidrone Competition 2025**

## Objective
Develop and simulate autonomous navigation logic for a path-following Parrot Mambo quadrotor.

## Methodology
- Developed the autonomous flight system in Simulink, integrating custom flight logic, sensing and control on a nonlinear multicopter model.
- Engineered a machine vision pipeline (colour-channel thresholding, filtering and path geometry extraction) that supplies real-time navigation decisions.
- Structured the flight logic as a Stateflow finite state machine: hover, turn, move and land.
- Implemented closed-loop PID control with autonomous turning, hover, landing and line-loss recovery in the 3D simulation environment.

## Tools
MATLAB, Simulink, Stateflow

## Results
![1](1.png)

![](2.png)

![1](3.png)

![1](4.png)

![1](5.png)

![1](6.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `1.png` | Autonomous track following in the 3D simulation |
| `2.png` | Top-level Simulink architecture |
| `3.png` | Track view with binary path mask and camera feed |
| `4.png` | Image processing and path detection logic |
| `5.png` | State estimator |
| `6.png` | Stateflow flight logic: move, turn, hover and land |

[Back to main portfolio](../README.md)
