# Topic 13: Time-series analysis

## 1. Theoretical explanation
Trend, seasonality, autocorrelation and simple forecast.

## 2. Mathematical formulation
Time-series decomposition: Yₜ=Tₜ+Sₜ+εₜ (additive). ACF measures correlation at lag k; forecasting extrapolates estimated patterns.

## 3. Worked example and implementation
Run `python topic_codes/topic13.py` from the project root. The script reads its own CSV dataset and prints the worked statistical analysis.

## 4. Dataset analysis
Dataset: `datasets/topic13_time_series.csv`. This assignment package uses a reproducible synthetic dataset generated with NumPy seed 4131. It is topic-relevant demonstration data, not a real-world survey or Kaggle download. Synthetic data was used consistently to keep the archive self-contained and avoid licensing/privacy issues.

## 5. Expected statistical output
See `outputs/topic13_analysis.txt` after running the script. Output includes the required topic-specific statistics or model result.

## 6. Interpretation
Interpretation cues and a concise conclusion are included in the analysis output. Use the result with assumptions and limitations stated.

## 7. Visualization
Generated figures, where applicable, are saved in `figures/` with the topic number in the filename.
