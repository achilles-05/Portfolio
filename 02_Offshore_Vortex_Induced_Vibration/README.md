# Vortex-Induced Vibration and Fatigue of Offshore Structures (15 MW Wind Turbine Blades)

Vortex-induced vibration (VIV) accumulates fatigue damage in offshore wind turbine blades during idling. The same fluid-structure resonance mechanism governs the integrity of subsea pipelines, risers and process pipework, where the engineering problem is identical: predict when vortex shedding locks on to a structural natural frequency, and define an operating envelope that avoids it.

**`URANS CFD` `Overset Dynamic Meshing` `Structural Dynamics` `Fatigue Loading` `Gaussian Process Regression`**

## Objective
Peer-reviewed paper accepted at the 32nd International Congress on Sound and Vibration (ICSV32), Istanbul, July 2026, co-authored with Prof. Nabanita Datta (N. Datta, S. Kumawat). Quantifies unsteady aerodynamic loading and root stress in the idling blades of the IEA 15 MW offshore reference turbine to derive pitch-based mitigation strategies.

## Methodology
- Configured URANS simulations (k-ω SST turbulence closure) in ANSYS Fluent with overset dynamic meshing and transverse aerofoil motion.
- Generated structured quadrilateral meshes with inflation layers (y+ < 1), and verified grid independence between 4.8 and 5.4 million cells.
- Extracted lift and drag time histories and wake structures to construct spanwise load distributions across seven FFA-W3 aerofoil sections.
- Transferred the resulting lift and drag loads to the modelled blade in ANSYS Mechanical for structural analysis.
- Executed a parametric study across 5 wind speeds and 5 pitch angles for root stress evaluation.
- Trained a Gaussian Process Regressor (Matérn 3/2 kernel, 5-fold cross-validation) on 25 high-fidelity cases to predict root stress between simulated conditions at about 0.8% RMSE.
- Recommended over-feathering to 100° at 25 m/s, attenuating peak flap-wise stress by about 20% relative to standard feathering.

## Tools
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
| `DynamicMeshing.wbpj` | ANSYS Workbench project for the dynamic mesh configuration |
| `VIV1Animation.mp4` | Animation of the vortex-induced vibration simulation |
| `blade.png` | Blade geometry |
| `mesh.png` | CFD mesh |
| `setup.png` | ANSYS Fluent configuration |
| `load_distribution.png` | Edgewise load along the blade span at 0° and 13° pitch |
| `viv_contours.png` | Flow-field contours |

[Back to main portfolio](../README.md)
