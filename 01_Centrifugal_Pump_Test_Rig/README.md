# Centrifugal Pump Test Rig: Hydraulic Performance Characterisation and Root Cause Analysis

Centrifugal pumps underpin slurry transport, process water, mine dewatering and hydrocarbon transfer across virtually every mine, plant and terminal. This project addresses the core reliability question: when a pump departs from its curve, does the deviation originate in the machine or in the surrounding hydraulic system? Root cause analysis attributed the head deficit to suction-side losses and gauge placement offset rather than pump degradation.

**`Centrifugal Pumps` `Performance Testing` `VFD Speed Control` `Affinity Laws` `System Curves` `Uncertainty Analysis` `Python`**

## Objective
Smart India Hackathon SIH2026 (Mechanical Category): design, fabricate and instrument a closed-loop water test rig for a 0.37 kW centrifugal pump, and benchmark its head-capacity performance against the specified reference curve.

## Methodology
- Directed a 6-member team through design and fabrication of the rig: reservoir, 0.37 kW centrifugal pump, throttling valve, paddle-wheel flowmeter, and suction and discharge pressure gauges.
- Developed the complete CAD assembly in `Pump_Test_Rig.step`: base frame, tank, suction and discharge lines, pump, flowmeter, gauges and VFD stand.
- Characterised two shaft speeds under variable frequency drive control: 2900 rpm (12 - 42 L/min) and 2400 rpm (12 - 36 L/min).
- Benchmarked indicated head against the reference curve and isolated the deficit to suction-side losses and gauge placement.
- Applied corrections for estimated suction-line loss and a constant 0.45 m gauge placement offset.
- Verified hydraulic similarity between both speeds through affinity-law scaling.
- Constructed the system curve and resolved the operating point in Python.
- Awarded 94% by the judging panel and ranked in the top 30 nationally.

![CAD model](cad_model.webp)

## Analysis Pipeline
1. Ingest `pump_test_data.csv` and compute hydraulic power from flow and corrected head.
2. Quantify head deficit against the reference curve at every test point.
3. Generate head-capacity and efficiency characteristics for both speeds.
4. Intersect the 2900 rpm pump curve with the system curve (2.0 m static head, K = 0.0037 m/(L/min)²).
5. Propagate ±2% flow and ±0.10 m head uncertainty into hydraulic power.

Execute `python pump_analysis.py` with the CSV in the same folder.

## Tools
Python (NumPy, Pandas, Matplotlib)

## Results

| Speed [rpm] | Flow [L/min] | Indicated head [m] | Reference head [m] | Corrected head [m] | Indicated deficit | Efficiency (est.) |
|------|------|------|------|------|------|------|
| 2900 | 12 | 11.29 | 11.97 | 12.02 | 5.7% | 8.7% |
| 2900 | 24 | 10.19 | 11.29 | 11.24 | 9.7% | 14.7% |
| 2900 | 36 | 8.60 | 10.14 | 10.16 | 15.2% | 17.3% |
| 2900 | 42 | 7.55 | 9.40 | 9.45 | 19.7% | 17.2% |
| 2400 | 12 | 7.43 | 8.12 | 8.16 | 8.5% | 6.3% |
| 2400 | 24 | 6.38 | 7.44 | 7.43 | 14.2% | 10.3% |
| 2400 | 36 | 4.70 | 6.29 | 6.26 | 25.3% | 11.2% |

- Indicated head fell 5.7 - 25.3% below the reference curve, with a mean deficit of about 13%. The deficit widens with flow as suction-line losses escalate.
- Following correction, head converges with the reference curve to within 0.05 m at every test point.
- Affinity-law scaling to 2900 rpm collapses both speeds onto a single characteristic with 43 mm RMS scatter.
- Computed operating point at 2900 rpm: approximately 44 L/min at 9.1 m, marginally beyond the maximum tested flow.
- Hydraulic power uncertainty: 2.2 - 2.6%.

![Head curves](head_curves.webp)
![Performance map](performance_map.webp)
![Efficiency, power and uncertainty](efficiency_power_uncertainty.webp)

## Files in This Folder

| File | Description |
|------|-------------|
| `Pump_Test_Rig.step` | CAD assembly of the rig, compatible with any STEP-capable CAD package |
| `cad_model.webp` | Render of the CAD assembly |
| `pump_test_data.csv` | Head, flow and power data at 2900 and 2400 rpm (11 test points) |
| `pump_analysis.py` | Python analysis pipeline |
| `head_curves.webp` | Head-capacity curves |
| `performance_map.webp` | Performance map |
| `efficiency_power_uncertainty.webp` | Efficiency, power and uncertainty plots |

`pump_analysis.py` generates three plots: `head_vs_flow.png`, `efficiency_vs_flow.png` and `system_curve_operating_point.png`.

[Back to main portfolio](../README.md)
