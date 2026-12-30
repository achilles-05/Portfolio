# Centrifugal Pump Test Rig: Performance Testing and Head-Loss Diagnosis

## Why it matters in mining, energy and resources
Centrifugal pumps move slurry, process water, dewatering flows and hydrocarbons on almost every mine, plant and terminal. This project covers the core reliability question for them: is the pump off its curve, and is the cause the pump or the system around it? Here the shortfall came from the suction side and gauge placement, not the pump.

**`Pump Testing` `Python` `VFD Speed Control` `Affinity Laws` `System Curves` `Uncertainty Analysis`**

## Objective
Smart India Hackathon SIH2026 (Mechanical Category). Design and build a closed water test loop for a 0.37 kW centrifugal pump and compare its head-flow performance with the problem-statement reference curve.

## Details
- Led a team of 6 to design and build the loop - tank, 0.37 kW centrifugal pump, throttling valve, paddle-wheel flow meter, and suction and discharge pressure gauges.
- CAD model of the rig in `Pump_Test_Rig.step` - base frame, water tank, suction and discharge lines, pump, flow meter, gauges and VFD stand.
- Covered two motor speeds set with a VFD: 2900 rpm (12 - 42 L/min) and 2400 rpm (12 - 36 L/min).
- Compared gauge head with the reference curve and traced the shortfall to suction-side losses and gauge placement.
- Corrected the head for estimated suction-line loss and a constant 0.45 m gauge placement offset.
- Checked the two speeds against each other with the affinity laws.
- Built a system curve and calculated the operating point in Python.
- Scored 94% from the judges and ranked in the top 30 nationally.

![CAD model](cad_model.webp)

## Analysis Steps
1. Load `pump_test_data.csv` and calculate water power from flow and corrected head.
2. Calculate the head deficit against the reference curve at each point.
3. Plot head-flow and efficiency-flow curves for both speeds.
4. Intersect the 2900 rpm pump curve with the system curve (2.0 m static head, K = 0.0037 m/(L/min)²).
5. Estimate water-power uncertainty from ±2% flow and ±0.10 m head.

Run `python pump_analysis.py` with the CSV in the same folder.

## Tools Used
Python (NumPy, Pandas, Matplotlib)

## Results

| Speed [rpm] | Flow [L/min] | Gauge head [m] | Reference head [m] | Corrected head [m] | Gauge deficit | Efficiency (est.) |
|------|------|------|------|------|------|------|
| 2900 | 12 | 11.29 | 11.97 | 12.02 | 5.7% | 8.7% |
| 2900 | 24 | 10.19 | 11.29 | 11.24 | 9.7% | 14.7% |
| 2900 | 36 | 8.60 | 10.14 | 10.16 | 15.2% | 17.3% |
| 2900 | 42 | 7.55 | 9.40 | 9.45 | 19.7% | 17.2% |
| 2400 | 12 | 7.43 | 8.12 | 8.16 | 8.5% | 6.3% |
| 2400 | 24 | 6.38 | 7.44 | 7.43 | 14.2% | 10.3% |
| 2400 | 36 | 4.70 | 6.29 | 6.26 | 25.3% | 11.2% |

- Gauge head was 5.7 - 25.3% below the reference curve, about 13% on average. The gap grows with flow as suction-line loss rises.
- After correction, head agrees with the reference curve to within 0.05 m at every point.
- Scaled to 2900 rpm with the affinity laws, both speeds collapse onto one curve with 43 mm RMS scatter.
- Calculated operating point at 2900 rpm: about 44 L/min at 9.1 m, slightly beyond the highest flow in the data.
- Water-power uncertainty: 2.2 - 2.6%.

![Head curves](head_curves.webp)
![Performance map](performance_map.webp)
![Efficiency, power and uncertainty](efficiency_power_uncertainty.webp)

## Files in This Folder

| File | Description |
|------|-------------|
| `Pump_Test_Rig.step` | CAD model of the rig, opens in any STEP-compatible CAD package |
| `cad_model.webp` | Image of the CAD model |
| `pump_test_data.csv` | Head, flow and power data at 2900 and 2400 rpm (11 points) |
| `pump_analysis.py` | Python analysis script |
| `head_curves.webp` | Head-flow curves |
| `performance_map.webp` | Performance map |
| `efficiency_power_uncertainty.webp` | Efficiency, power and uncertainty plots |

Running `pump_analysis.py` saves three plots: `head_vs_flow.png`, `efficiency_vs_flow.png` and `system_curve_operating_point.png`.

[Back to main portfolio](../README.md)
