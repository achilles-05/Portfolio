# Critical Minerals: Graphite Export Forecasting

Graphite is a critical mineral and the dominant anode material in lithium-ion batteries. Forecasting volatile commodity exports presents the same challenge that mining operations face in sales, stockpile and logistics planning: short records, seasonality and abrupt spikes.

**`Commodity Forecasting` `SARIMAX` `LSTM` `Temporal Convolutional Networks` `Hybrid Residual Learning` `Python`**

## Objective
Forecast monthly graphite export value to December 2027 and benchmark statistical against deep learning architectures.

## Methodology
- Modelled monthly export value from 2017 with SARIMAX, stacked LSTM, temporal convolutional (TCN, dilation factors 1 to 32) and hybrid SARIMAX + LSTM residual-learning architectures.
- Stabilised variance and suppressed trend and seasonality through log transformation, seasonal differencing and feature scaling.
- Evaluated model performance with RMSE and MAPE, then generated recursive multi-step forecasts.

## Tools
Python, TensorFlow / Keras, statsmodels, scikit-learn, NumPy, Pandas, Matplotlib

## Results
![1](1.png)
![1](2.png)
![1](3.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `MH_SARIMA1_1.ipynb` | SARIMAX forecast |
| `MH_LSTM1_1.ipynb` | Stacked LSTM forecast to December 2027 |
| `MH_TCN1_1.ipynb` | Temporal convolutional network (TCN) forecast |
| `MH_Hybrid1_1.ipynb` | Hybrid SARIMAX + LSTM forecast |
| `1.png` | Historical series and forecast to December 2027 |
| `2.png` | Actual vs predicted, TCN |
| `3.png` | Actual vs predicted, hybrid model |

Each notebook requests the dataset as a CSV upload when executed in Google Colab.

[Back to main portfolio](../README.md)
