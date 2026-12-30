# GPS-Free Autonomous Drone Navigation (Simulation)

## Why it matters in mining, energy and resources
GPS does not reach underground workings, tanks or stopes. This simulated drone navigates using only its downward camera, with recovery when it loses the line, which is the control problem behind autonomous inspection in confined spaces.

## Objective
Develop and simulate autonomous navigation logic for a path following Parrot Mambo quadrotor platform.

## Details
- Designed and simulated a fully autonomous drone in Simulink using the Parrot Mambo, building custom flight logic, sensing, and control.
- Utilised Computer vision and image processing to create a pipeline for thresholding, filtering, and binary path geometry extraction for navigation decisions.
- Implemented PID control with autonomous turning, hovering, landing, and line-loss recovery in the 3D simulation environment.

## Tools Used
MATLAB, Simulink, Onramp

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
