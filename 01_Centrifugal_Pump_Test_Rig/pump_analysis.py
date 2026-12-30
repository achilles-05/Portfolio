"""
Centrifugal pump test-rig script
Run: python pump_analysis.py
Requires: pandas, numpy, matplotlib
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "pump_test_data.csv"
df = pd.read_csv(DATA_FILE)

# Basic hydraulic calculations
RHO = 1000.0       # kg/m^3, water near room temperature
G = 9.81           # m/s^2
df["flow_m3_s"] = df["flow_L_min"] / 60000.0
df["water_power_W_recalculated"] = RHO * G * df["flow_m3_s"] * df["corrected_pump_head_m"]
df["efficiency_recalculated_pct"] = (
    100 * df["water_power_W_recalculated"] / df["electrical_input_power_W"]
)

# Approximate percentage gap between reference curve and apparent gauge result
df["apparent_head_deficit_pct"] = (
    100 * (df["reference_curve_head_m"] - df["measured_head_m"])
    / df["reference_curve_head_m"]
)
print("\\nSample data with calculated efficiency:")
print(df[["speed_rpm","flow_L_min","measured_head_m",
          "corrected_pump_head_m","efficiency_recalculated_pct",
          "apparent_head_deficit_pct"]].round(2).to_string(index=False))

# Head-flow curves
fig, ax = plt.subplots(figsize=(8,5))
for rpm, group in df.groupby("speed_rpm"):
    group = group.sort_values("flow_L_min")
    ax.plot(group["flow_L_min"], group["reference_curve_head_m"], "--",
            label=f"{rpm} rpm reference")
    ax.scatter(group["flow_L_min"], group["measured_head_m"],
               label=f"{rpm} rpm apparent measured")
    ax.plot(group["flow_L_min"], group["corrected_pump_head_m"], "o-",
            label=f"{rpm} rpm corrected")
ax.set_xlabel("Flow rate (L/min)")
ax.set_ylabel("Head (m)")
ax.set_title("Pump head vs flow")
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.savefig("head_vs_flow.png", dpi=180)

# Efficiency-flow curve
fig, ax = plt.subplots(figsize=(8,5))
for rpm, group in df.groupby("speed_rpm"):
    group = group.sort_values("flow_L_min")
    ax.plot(group["flow_L_min"], group["efficiency_recalculated_pct"], "o-",
            label=f"{rpm} rpm")
ax.set_xlabel("Flow rate (L/min)")
ax.set_ylabel("Overall efficiency (%)")
ax.set_title("Estimated overall efficiency vs flow")
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.savefig("efficiency_vs_flow.png", dpi=180)


Q = np.linspace(0, 50, 500)  # L/min
H_static = 2.0               # m
K = 0.0037                   # m/(L/min)^2; 
H_system = H_static + K * Q**2
H_pump = 12.2 * (1 - 0.30 * (Q/48.0)**2)  
i = np.argmin(np.abs(H_system - H_pump))
Q_op, H_op = Q[i], H_system[i]
fig, ax = plt.subplots(figsize=(8,5))
ax.plot(Q, H_pump, label="Pump curve, 2900 rpm")
ax.plot(Q, H_system, label="system curve")
ax.scatter(Q_op, H_op, s=70, label=f"Operating point: {Q_op:.1f} L/min, {H_op:.1f} m")
ax.set_xlabel("Flow rate (L/min)")
ax.set_ylabel("Head (m)")
ax.set_title("System curve and operating point")
ax.set_ylim(bottom=0)
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.savefig("system_curve_operating_point.png", dpi=180)

# Simple uncertainty
# Q uncertainty ±2% and head uncertainty ±0.10 m .
df["relative_Q_uncertainty"] = 0.02
df["absolute_H_uncertainty_m"] = 0.10
df["relative_water_power_uncertainty_pct"] = 100*np.sqrt(
    df["relative_Q_uncertainty"]**2 +
    (df["absolute_H_uncertainty_m"]/df["corrected_pump_head_m"])**2
)
print("\\n water-power uncertainty (%):")
print(df[["speed_rpm","flow_L_min","relative_water_power_uncertainty_pct"]]
      .round(2).to_string(index=False))

plt.show()
