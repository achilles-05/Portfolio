# High-Pressure Gas Jet Noise: Spectral Analysis

High-pressure gas discharge through valves, vents and nozzles generates intense tonal noise. The analysis chain applied here (Welch power spectral density, harmonic verification and time-frequency spectrogram) is also the foundation of vibration-based condition monitoring for rotating equipment, where a discrete tone and its harmonics identify a specific fault.

**`Spectral Analysis` `Signal Processing` `Aeroacoustics` `Compressible Flow` `Python` `LabVIEW`**

## Objective
Isolate and characterise the screech tone of an underexpanded supersonic jet from high-sample-rate microphone data.

## Methodology
- Operated an underexpanded jet from a 10 mm converging nozzle at nozzle pressure ratios (NPR) of 2.6 to 4.2.
- Acquired the near-field microphone signal in LabVIEW through an NI DAQ at 204.8 kHz.
- Converted voltage to acoustic pressure using the microphone calibration sensitivity.
- Computed Welch power spectral density in Python (Hann window, 16384-point segments, 50% overlap, 12.5 Hz resolution) and extracted the screech fundamental as the most prominent narrowband peak above the broadband mixing noise.
- Verified harmonics at 2f and 3f, computed fully expanded jet conditions (Mj, Uj, Dj) and the screech Strouhal number, and benchmarked screech frequency against Tam's empirical model.
- Confirmed tonal stationarity throughout each run by spectrogram.

## Procedure
1. Set NPR on the settling chamber and allow stagnation pressure to stabilise.
2. Record the microphone channel in LabVIEW for each NPR and export to .lvm.
3. Execute `screech_psd.py` on the exported files in `data/`.

## Tools
LabVIEW, NI DAQ, Python (NumPy, SciPy, Matplotlib)

## Results

| NPR | Mj | Screech f [Hz] | Tam model [Hz] | St |
|-----|----|----|----|----|
| 2.6 | 1.25 | 19627 | 18428 | 0.54 |
| 3.0 | 1.36 | 16198 | 15331 | 0.43 |
| 3.4 | 1.45 | 13236 | 13509 | 0.34 |
| 3.8 | 1.52 | 11803 | 12254 | 0.30 |
| 4.2 | 1.59 | 10932 | 11312 | 0.27 |

- Distinct screech fundamental resolved at every NPR, 30 - 43 dB above the broadband noise, with harmonics at 2f and 3f.
- Screech frequency decreases with NPR as shock cell spacing increases, within 7% of Tam's model at every condition.


![Spectrogram](spectrogram.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `results_summary.txt` | Screech frequency, harmonics and sound levels at each pressure ratio |
| `spectrogram.png` | Spectrogram of the microphone signal |

Raw recordings and the processing script are not stored in this folder.

[Back to main portfolio](../README.md)
