# Vortex-Induced Vibrations (CFD)

## Objective
Paper accepted at International Congress of Sound and Vibrations, Istanbul, ICSV32. Investigated unsteady aerodynamic loads caused by vortex shedding behavior in commercial large scale 15MW wind turbine blades in order to recommend mitigation and pitching strategies. 

## Details
- Set up URANS/DES simulations in ANSYS Fluent with dynamic meshing and analyzed turbulence modelling.
- Generated and validated high-quality meshes, conducted mesh study, successfully implemented dynamic meshing and FSI structural modelling.
- Worked on lift/drag time histories and flow structures to produce load distributions for further analysis.
- Performed ANSYS Mechanical analysis of obtained lift and drag loads on modelled blade.
- Did parametric study of lift and drag across 5 wind speeds and 5 pitch angles for root stress evaluation.
- Applied ML techniques to smartly predict behaviour at any condition and efficiently recommend pitching strategy for mitigation of VIV.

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
