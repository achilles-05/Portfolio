# Vortex-Induced Vibration and Fatigue of Offshore Structures (15 MW Wind Turbine Blades)

## Why it matters in mining, energy and resources
Vortex-induced vibration (VIV) uses up the fatigue life of offshore wind turbine blades. The same mechanism is a known integrity concern for subsea pipelines, risers and pipework, where the engineering question is also when shedding locks on to a natural frequency and how to stay away from it.

## Objective
Paper accepted at the 32nd International Congress on Sound and Vibration (ICSV32), Istanbul, July 2026. Co-authored with Prof. Nabanita Datta (N. Datta, S. Kumawat). Investigated unsteady aerodynamic loads caused by vortex shedding behavior in commercial large scale 15MW wind turbine blades in order to recommend mitigation and pitching strategies. 

## Details
- Set up URANS (k-ω SST) simulations in ANSYS Fluent with dynamic meshing and analyzed turbulence modelling.
- Generated and validated high-quality meshes, conducted mesh study, successfully implemented dynamic meshing and FSI structural modelling.
- Worked on lift/drag time histories and flow structures to produce load distributions for further analysis.
- Performed ANSYS Mechanical analysis of obtained lift and drag loads on modelled blade.
- Did parametric study of lift and drag across 5 wind speeds and 5 pitch angles for root stress evaluation.
- Trained a Gaussian Process Regressor on 25 high-fidelity cases to predict root stress between simulated conditions (about 0.8% RMSE).
- Recommended over-feathering to 100° at 25 m/s, which cut peak flap-wise stress by about 20% compared with standard feathering.

## Tools Used
ANSYS Fluent, ANSYS Mechanical, MATLAB

## Results
![VIV](viv_contours.png)
![setup](setup.png)
![Mesh](mesh.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `ICSV32_VIV_blade-idling_FINAL (1).pdf` | Full conference paper |
| `Poster.pdf` | Conference poster |
| `DynamicMeshing.wbpj` | ANSYS Workbench project file for the dynamic mesh setup |
| `VIV1Animation.mp4` | Animation of the vortex-induced vibration simulation |
| `blade.png` | Blade geometry |
| `mesh.png` | CFD mesh |
| `setup.png` | ANSYS Fluent setup |
| `load_distribution.png` | Edgewise load along the blade span at 0° and 13° pitch |
| `viv_contours.png` | Flow contours |

[Back to main portfolio](../README.md)
