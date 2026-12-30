# Shreeji Kumawat | Mechanical Engineering for Mining, Energy and Resources

**Pumps and rotating equipment · Mining equipment controls · Reliability and fault diagnosis · Offshore vibration and fatigue · Critical minerals**

Third-year Mechanical Engineering (Honours) student at Monash University, Melbourne. I want to build
my career in mining, energy and resources, on the equipment that keeps a site producing, and I am
looking for a summer 2027/28 vacation program.

[Website](https://achilles-05.github.io/Website/) · [LinkedIn](https://www.linkedin.com/in/shreejik) · shreejikumawat@gmail.com

## Why resources

- **Oil and gas infrastructure:** interned at MEIL on the Padur-II Strategic Crude Oil Reserve, a 2.5 million tonne underground storage facility in unlined rock caverns. Assisted with documentation of the seepage water pumping and effluent treatment system, and drew pump skids and pipe supports for fabrication.
- **Mining equipment:** built a virtual hydraulic excavator with a PLC that diagnoses its own faults.
- **Offshore integrity:** co-authored a peer-reviewed paper on vortex-induced vibration, also a known fatigue concern for subsea pipelines and risers.
- **Keeping plant running:** first-line fault finding on an automated robotic line at MMAPT Robotics.

## Start here

| Project | Sector | What it shows |
|---|---|---|
| [Virtual Hydraulic Excavator](https://achilles-05.github.io/virtual-excavator/) ([code](https://github.com/achilles-05/virtual-excavator)) | Mining equipment | Hydraulics, PLC control, 29 of 29 fault test cases diagnosed in simulation |
| [Centrifugal Pump Test Rig](01_Centrifugal_Pump_Test_Rig) | Pumps, rotating equipment | Head shortfall traced to suction losses and gauge placement |
| [Offshore Vortex-Induced Vibration](02_Offshore_Vortex_Induced_Vibration) | Offshore energy | CFD, fatigue, machine learning, peer-reviewed paper |
| [Graphite Export Forecasting](03_Critical_Minerals_Graphite_Forecasting) | Critical minerals | Commodity forecasting in Python |
| [Big Battery Black Box](https://achilles-05.github.io/big-battery-black-box/) ([code](https://github.com/achilles-05/big-battery-black-box)) | Energy storage | Condition monitoring, 95 of 100 simulated faults diagnosed correctly |
| [Wind Farm Commissioning Twin](https://achilles-05.github.io/uungula-commissioning-twin/) ([code](https://github.com/achilles-05/uungula-commissioning-twin)) | Wind energy | Commissioning, punch lists, critical path |

## Technical skills

**Rotating Equipment, Pumps & Fluid Systems**
`Centrifugal Pumps` `Pump & System Curves` `Head & Efficiency Testing` `Affinity Laws` `VFD Speed Control` `Suction Losses` `Pipe Friction & Pressure Drop` `Flowmeter Calibration` `Heat Exchangers` `Hydraulic Systems (Simulated)` `Uncertainty Analysis`

**Reliability, Integrity & Condition Monitoring**
`Fault Finding & Diagnosis` `FMEA` `Vibration Analysis` `Vortex-Induced Vibration (VIV)` `Spectral Analysis (Welch PSD)` `Fatigue Analysis` `Materials & Tensile Testing` `Condition Monitoring Algorithms`

**CFD, FEA & Simulation**
`ANSYS Fluent` `ANSYS Mechanical / Workbench` `OpenFOAM` `OpenFAST` `Turbulence Modelling (k-ω SST, k-ε)` `RANS / URANS` `Dynamic Meshing` `Fluid-Structure Interaction (FSI)` `Heat Transfer Analysis` `Static, Fatigue & Buckling Analysis` `High Performance Computing`

**Mechanical Design & Drawings**
`SolidWorks` `Autodesk Inventor` `AutoCAD` `AutoCAD Civil 3D` `CATIA` `Creo Parametric` `Fusion 360` `Onshape` `Revit` `General Arrangement & Fabrication Drawings` `Bills of Materials` `Weld Symbols` `GD&T & Tolerance Stack-Ups` `Pump Skids & Pipe Supports` `DFMA`

**Workshop & Fabrication**
`MIG / TIG / Arc Welding` `Lathe` `Milling` `Drilling` `CNC Milling` `Sheet Metal Work` `Fitting, Tapping & Threading` `Laser Cutting` `3D Printing (FDM)`

**Automation & Control**
`PLC Programming (IEC 61131-3 Structured Text)` `PID & Closed-Loop Control` `Sensors & 4-20 mA Signals` `Pneumatics` `Conveyors & Material Handling` `Industrial Robotics` `OPC UA` `ROS / ROS2` `Simulink` `Arduino (C/C++)` `Raspberry Pi` `Machine Vision (OpenCV)`

**Data & Machine Learning**
`Python` `MATLAB` `Predictive Modelling` `Surrogate Modelling` `Time-Series Forecasting` `Uncertainty Quantification` `pandas` `NumPy / SciPy` `scikit-learn` `PyTorch` `Power BI` `LabVIEW` `C / C++` `Git & GitHub` `Streamlit`

## Projects

Each folder has a README with method, results and files.

### [01 · Centrifugal Pump Test Rig: Performance Testing and Head-Loss Diagnosis](01_Centrifugal_Pump_Test_Rig)
**`Rotating Equipment` `Pump Curves` `VFD` `Performance Testing`**

Led a team of 6 to design and build a closed water loop with a 0.37 kW centrifugal pump, throttling valve, flow meter and pressure gauges. Compared head and efficiency against flow at two VFD speeds, and traced an average 13% head shortfall to suction-side losses and gauge placement. Wrote the test report with uncertainty analysis, system curve and operating point. Judges' score: 94%.

> **Top 30 Nationally**

### [02 · Vortex-Induced Vibration and Fatigue of Offshore Structures (15 MW Wind Turbine Blades)](02_Offshore_Vortex_Induced_Vibration)
**`Offshore Energy` `Fatigue` `VIV` `ANSYS Fluent` `Machine Learning`**

CFD with dynamic meshing (k-ω SST) to find the oscillating loads that shake a 15 MW offshore blade, and a Gaussian Process model that predicts root stress at untested conditions (about 0.8% RMSE). The recommended setpoint cut peak flap-wise stress by about 20% at 25 m/s. The same mechanism drives fatigue in subsea pipelines and risers.

> **N. Datta, S. Kumawat, 32nd International Congress on Sound and Vibration (ICSV32), Istanbul, July 2026. Peer-reviewed, reviewer scores of 10/10.**

### [03 · Critical Minerals: Graphite Export Forecasting](03_Critical_Minerals_Graphite_Forecasting)
**`Graphite` `Commodity Forecasting` `Python` `Machine Learning`**

Forecast monthly export values of graphite, a critical mineral used in battery anodes, using monthly data from 2017. Built and compared SARIMAX, LSTM, temporal convolutional and hybrid models, with log transforms to handle sharp spikes.

### [04 · High-Pressure Gas Jet Noise: Spectral Analysis](04_High_Pressure_Gas_Jet_Noise)
**`Spectral Analysis` `Condition Monitoring` `LabVIEW` `Python`**

Identified the discharge tone of a high-pressure (underexpanded) air jet at five pressure ratios, from 10.9 to 19.6 kHz, within about 7% of an empirical model. Used Welch power spectral density in Python on microphone data logged in LabVIEW, the same spectral method used in vibration-based condition monitoring of rotating equipment.

### [05 · Materials Testing: Tensile Testing to Failure of Composite Laminates](05_Materials_Tensile_Testing)
**`Materials Testing` `Failure Modes` `UTM`**

Fabricated laminate coupons and tested them to failure on a universal testing machine. Compared stiffness and strength with theory and classified failure modes, the starting point for materials integrity and failure analysis work.

### [06 · Flow Separation Control: Multi-Element Wing Design and CFD](06_Flow_Separation_Control_CFD)
**`ANSYS Fluent` `CFD` `Design Optimisation`**

National finalist. Designed a two-element high-lift wing (an F1 rear wing) and sized the slot gap to keep flow attached under an adverse pressure gradient, the same problem that limits pump diffusers and expanding pipework. Validated in ANSYS Fluent.

> **Top 10 of 6,800+**

### [07 · Rescue Robot for Unstable Ground and Debris](07_Rescue_Robot_Hazardous_Environments)
**`Fusion 360` `Rough Terrain` `Payload Handling`**

Designed a rescue robot for debris and collapsed structures inside a 4-hour limit: chassis, rough-terrain mobility, payload handling and tool changes.

> **1st Place**

### [08 · GPS-Free Autonomous Drone Navigation (Simulation)](08_GPS_Free_Autonomous_Drone)
**`Autonomy` `Computer Vision` `Simulink`**

Simulated a drone that navigates by downward camera alone, with no GPS, using a real-time image-processing pipeline and PID control. GPS-free navigation is also what underground and confined-space inspection needs.

> **National Qualifier**

### [09 · Robotic Arm Kinematics and Operator Interface](09_Robotic_Arm_Remote_Operation)
**`Automation` `Operator HMI` `Python`**

Scored a perfect 100/100. Wrote an inverse-kinematics solver and motion planner (900+ lines of Python) with an operator screen that turns target positions into safe joint movements, with reach limits, obstacle avoidance and automatic re-planning.

> **1st Runner-Up**

### [10 · Earth Observation Scheduling and Route Optimisation](10_Earth_Observation_Scheduling)
**`Python` `Optimisation` `Route Planning` `Scheduling`**

Schedules satellite images over a target area under strict pointing and stability limits, using feasibility filtering and a 2-opt route search. Final score 1.2756 in a 48-hour hackathon.

### [11 · Statistical Modelling on Large Datasets](11_Statistical_Modelling_Large_Datasets)
**`Python` `Statistics` `Time-Series Analysis`**

Statistical models built for the International Quant Championship. Gold Level, top 2.3% of about 150,000 entrants.

## Experience

- **Summer Research Assistant (ASPIRE) - Wall Friction in Turbulent Channel Flow**, Monash Engineering `Nov 2026 - Present`
- **Product Processing Assistant - Automated Robotic Line**, MMAPT Robotics, Bosch Australia Headquarters `Nov 2026 - Present`
- **Engineering Intern - Padur-II Strategic Crude Oil Reserve**, Megha Engineering & Infrastructures Ltd. [MEIL] `May 2026 - Jul 2026`
- **CFD Consultancy Intern - Wind Energy, Rotating Equipment**, WindStream Technologies Pvt. Ltd. `Mar 2026 - May 2026`
- **Engineering Intern - Computational Fluid Dynamics**, Feynman Aerospace `Nov 2025 - Jan 2026`
- **Project Intern - Fluid Dynamics**, Skyline Space `Oct 2025 - Nov 2025`
- **Research Intern - Fluids, Heat Transfer and Instrumentation Laboratories**, Mahindra University (Virginia Tech collaboration) `Jan 2025 - Jul 2025`
- **Mechanical Design Intern (CAD)**, Extrive Innovations Pvt. Ltd. `Oct 2024 - Dec 2024`

*Based in Melbourne. Open to relocating interstate for a summer 2027/28 mining, energy or resources vacation program.*
