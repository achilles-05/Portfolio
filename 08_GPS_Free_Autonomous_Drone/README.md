# GPS-Free Autonomous Inspection Drone (Simulation)

GPS does not reach underground workings, stopes or tanks, so a robot inspecting them has to find its own way. This simulated drone navigates using only its downward camera and recovers by itself when it loses the line, which is the control problem behind autonomous inspection in confined spaces.

**`Autonomy` `Machine Vision` `PID Control` `Flight Logic` `Simulink` `Stateflow`**

> 🏁 **Qualified for the National Round - MATLAB Minidrone Competition 2025**

## Objective
Develop and simulate autonomous navigation logic for a path-following Parrot Mambo quadrotor.

## Details
- Designed and simulated a fully autonomous drone in Simulink, with custom flight logic, sensing and control.
- Built a machine vision pipeline (thresholding, filtering and path geometry extraction) that feeds the navigation decisions.
- Wrote the flight logic as a Stateflow state machine: hover, turn, move and land.
- Implemented PID control with autonomous turning, hovering, landing and line-loss recovery in the 3D simulation environment.

## Tools Used
MATLAB, Simulink, Stateflow

## Result
![1](1.png)

![](2.png)

![1](3.png)

![1](4.png)

![1](5.png)

![1](6.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `1.png` | Drone following the track in the 3D simulation |
| `2.png` | Top-level Simulink model |
| `3.png` | Track view with the binary path mask and camera feed |
| `4.png` | Image-processing and path-detection logic |
| `5.png` | State estimator |
| `6.png` | Flight logic states: move, turn, hover and land |

[Back to main portfolio](../README.md)
