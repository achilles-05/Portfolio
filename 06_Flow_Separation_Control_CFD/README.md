# Flow Separation Control: Multi-Element Wing Design and CFD

Boundary layer separation under an adverse pressure gradient constrains the efficiency of pump diffusers, fans and expanding pipework. This project applies slot-gap flow control to re-energise the boundary layer and sustain attachment. The test case is a multi-element F1 rear wing developed for a national design challenge.

**`ANSYS Fluent` `XFOIL` `Boundary Layer Control` `CFD` `Aerofoil Design` `SolidWorks`**

> **Top 10 National Finalist of 6,800+ - BITS Pilani APOGEE Airfoil Design Challenge 2026**

## Overview

Complete aerodynamic design and CFD validation of a two-element F1 rear wing, optimised for maximum downforce under strict regulatory constraints. Configured for high-downforce circuits (Monaco, Hungary), targeting peak cornering grip with minimum straight-line drag penalty.

**Result: Cl = 3.8, validated through full CFD analysis**

[CAD Model 1](https://drive.google.com/file/d/1FCQnnI8KvCDwlGRdg6gfvAf2hpk9IwHA/view?usp=drive_link) · [CAD Model 2](https://drive.google.com/file/d/1q4ZtAoCKOVfjZ03RhYeyedJSQVujAi7J/view?usp=drive_link)


## Design Methodology

### 1 · Custom Aerofoil Generation

Both aerofoils were generated in XFOIL, derived from and heavily modified beyond established profiles:

**Main element** - derived from Eppler-423 (high-lift, low-Reynolds-number baseline):
- Maximum camber shifted significantly aft (trailing 50% of chord). This aft-loading relocates pressure recovery downstream, sustaining boundary layer attachment at high angles of attack
- Custom sine-wave thickness distribution applied iteratively to a final thickness of 16.05% of the 220 mm chord, satisfying the 15-20% structural rule without choking spanwise flow
- Deployed at **15.5° AoA**, deliberately below the 18° limit to secure flow attachment in turbulent wake and yaw conditions

**Flap** - derived from MSDH (Motor Sport High Downforce):
- Progressive camber scaling applied to the aft 30% of the flap, emulating a Kármán-Trefftz trailing edge (virtual Gurney flap effect)
- Imposes a steep Kutta condition angle, deflecting flow upward for peak suction beneath the rear axis
- Trailing edge spline smoothed to eliminate self-intersection and drag-inducing separation
- Thickness held at **12.87%**, compliant with the 10-14% rule
- Deployed at **27° relative AoA**


### 2 · Dimensional & AoA Strategy

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| Main chord | 220 mm (max) | Maximises low-pressure zone area |
| Flap chord | 120 mm (max) | Maximises suction peak |
| Total span | 1,050 mm (max) | Higher aspect ratio, reduced induced drag |
| Main AoA | 15.5° | Robust attachment, clean flow supply to the flap |
| Flap AoA | 27° relative | Maximum suction, strong ejector effect |


### 3 · Slot Gap Kinematics

Flap leading edge positioned with **4 mm horizontal overlap** and **8 mm vertical slot gap**, functioning as a high-pressure nozzle. The gap injects a high-velocity jet tangentially into the flap boundary layer from the pressure side, re-energising the near-wall flow and suppressing separation at the 27° deployment.


### 4 · Endplate Design & Vortex Management

Three slanted stretched-cylinder slots integrated into the upper-rear quadrant of the endplate, adjacent to the high-pressure leading zone of the flap. The slots disperse a single drag-inducing wingtip vortex into several smaller controlled structures, recovering straight-line speed without compromising cornering downforce.


## Key Results

| Metric | Value |
|--------|-------|
| Lift coefficient (Cl) | **3.8** |
| Validation | Full CFD analysis (ANSYS Fluent) |
| Competition result | **Top 10 National Finalist, BITS Pilani APOGEE 2026** |


## Tools & Concepts

`XFOIL` `ANSYS Fluent` `SolidWorks` `Multi-Element Aerodynamics`
`Boundary Layer Control` `Slot Gap Flow Control` `Vortex Management`
`Kármán-Trefftz Trailing Edge` `Induced Drag Reduction` `Kutta Condition`

## Files in This Folder

| File | Description |
|------|-------------|
| `AIRFOIL DESIGN CHALLENGE.pdf` | Round 1 technical submission |
| `Airfoil_Design_Challenge_BITS.f3d` | Fusion 360 CAD model |
| `Airfoil_Design_BITS.wbpj` | ANSYS Workbench project |

[Back to main portfolio](../README.md)
