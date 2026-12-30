# Critical Minerals: Graphite Export Forecasting

## Why it matters in mining, energy and resources
Graphite is a critical mineral and the main anode material in lithium-ion batteries. Forecasting volatile commodity exports is the same problem mining companies face in sales, stockpile and logistics planning: short data, seasonality and sudden spikes.

## Objective
Forecast monthly graphite export values to December 2027 and compare statistical and deep learning models.

## Details
- Modelled monthly graphite export values from 2017 with SARIMAX, LSTM, TCN and hybrid SARIMAX + LSTM models
- Used log transforms, differencing and scaling to handle sharp spikes in the series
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

Each notebook asks for the data as a CSV upload when run in Google Colab.

[Back to main portfolio](../README.md)
