# Time-Series Modeling for Engineering Data

## Objective
Analyze and model time-series data for export import EXIM data prediction and pattern extraction.

## Details
- Preprocessed time-series data and handled import/export pipelines using SARIMAX, LSTM and TCN models
- Evaluated model performance on temporal datasets and predicted future patterns.

## Tools Used
Python, NumPy, Pandas, Matplotlib

## Results
![1](1.png)
![1](2.png)
![1](3.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `MH_SARIMA1_1.ipynb` | SARIMAX forecast |
| `MH_LSTM1_1.ipynb` | LSTM forecast to December 2027 |
| `MH_TCN1_1.ipynb` | Temporal convolutional network (TCN) forecast |
| `MH_Hybrid1_1.ipynb` | Hybrid SARIMAX + LSTM forecast |
| `1.png` | Historical data and forecast to December 2027 |
| `2.png` | Actual vs predicted, TCN |
| `3.png` | Actual vs predicted, hybrid model |

The notebooks forecast monthly graphite export values, so the project is a small example of commodity forecasting for a mined material. Each notebook asks for the data as a CSV upload when run in Google Colab.

[Back to main portfolio](../README.md)
