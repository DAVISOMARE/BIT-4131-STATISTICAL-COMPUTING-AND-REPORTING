# Topic 08: Linear regression and least squares

## 1. Theoretical explanation
OLS model, coefficients, p-values, R-squared, residual diagnostics.

## 2. Mathematical formulation
OLS: y=Xβ+ε; β̂=(XᵀX)⁻¹Xᵀy when invertible. Residuals e=y−ŷ; R²=1−SSE/SST.

## 3. Worked example and implementation
Run `python topic_codes/topic08.py` from the project root. The script reads its own CSV dataset and prints the worked statistical analysis.

## 4. Dataset analysis
Dataset: `datasets/topic08_linear_regression.csv`. This assignment package uses a reproducible synthetic dataset generated with NumPy seed 4131. It is topic-relevant demonstration data, not a real-world survey or Kaggle download. Synthetic data was used consistently to keep the archive self-contained and avoid licensing/privacy issues.

## 5. Expected statistical output
See `outputs/topic08_analysis.txt` after running the script. Output includes the required topic-specific statistics or model result.

## 6. Interpretation
Interpretation cues and a concise conclusion are included in the analysis output. Use the result with assumptions and limitations stated.

## 7. Visualization
Generated figures, where applicable, are saved in `figures/` with the topic number in the filename.
