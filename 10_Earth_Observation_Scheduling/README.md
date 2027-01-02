# Earth Observation Scheduling and Route Optimisation

Satellite imagery supports mineral exploration, stockpile measurement and tailings monitoring across the resources sector. The scheduling core, visiting numerous targets under hard constraints with minimum actuation (a travelling salesman problem), is structurally equivalent to haul fleet dispatch and route planning for inspection robots.

**`Python` `Astrodynamics` `TSP Optimisation` `Scheduling Algorithms` `Orbital Mechanics`**

## Overview

Satellite imaging scheduling algorithm developed during the 418 Hackathon (Track: Lost-In-Space) as part of team Binary Brains.

Objective: maximise imaging coverage of a ground Area of Interest (AOI) under strict physical constraints (off-nadir view limits, smear rate limits, slew stabilisation requirements) with minimal attitude control effort.

**Final Score: 1.2756**


## Key Technical Contributions

### Simulator Defect Identification - First Team to Report the Case 3 Failure

Within 4 hours, identified and formally reported a fundamental simulator defect in Case 3: the evaluator enforced the 60° limit on **zenith angle** rather than **off-nadir angle**. At ~500 km altitude with ~1,009 km cross-track offset, Earth curvature drives the zenith angle systematically beyond 65°, rendering all Case 3 configurations mathematically unscorable. Confirmed by enforcing the correct formulation locally, under which Case 3 executed successfully.

### Algorithm Pipeline

```
AOI Grid (Serpentine) → Feasibility Filter (Off-Nadir ≤ 59.2°)
→ 2-Opt TSP (Min Slew Path) → SLERP + Hold Pad (0.3s Stabilisation)
→ Safe Imaging (Valid Frames)
```

### Constraint Handling

- **Smear limit (<0.05°/s):** strict 0.3 s static hold-pad stabilisation enforced before every frame, guaranteeing a 0.00°/s body rate and avoiding the greedy nadir-tracking trap
- **Off-nadir limit (≤60°):** footprint boundary locked to a 59.2° tracking angle to prevent controller overshoot from breaching the hard limit
- **Case 3 partial coverage:** eastern 45% of the AOI physically unreachable under constraints, resolved by adapting dynamically to a tighter 5×4 grid covering the reachable western 55%


## Results

| Metric | Case 1 | Case 2 | Case 3 |
|--------|--------|--------|--------|
| S_orbit | 1.2354 | 1.2568 | 1.3172 |
| Coverage | 0.9997 | 0.9937 | 1.0000 |
| Effort | 0.6104 | 0.7065 | 0.8890 |
| Time | 0.8316 | 0.8810 | 0.9496 |
| Smear | 1.0000 | 1.0000 | 1.0000 |
| Frames | 35/35 | 28/28 | 13/13 |

**Final Score: 1.2756**

## Files in This Folder

| File | Description |
|------|-------------|
| `my_submission.py` | Submitted scheduling algorithm (Python, NumPy, SGP4) |
| `418HackathonTM2S.pptx` | Team presentation |

[Back to main portfolio](../README.md)
