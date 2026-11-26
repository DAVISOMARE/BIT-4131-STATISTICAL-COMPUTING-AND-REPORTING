# Topic 22: Missing-data analysis and imputation

## 1. Theoretical explanation
Missingness profile, mean imputation and comparison.

## 2. Mathematical formulation
Imputation replaces missing values; mean imputation x_missing←mean(x_observed) is simple but can distort variance and associations. Missingness mechanisms: MCAR/MAR/MNAR.

## 3. Worked example and implementation
Run `python topic_codes/topic22.py` from the project root. The script reads its own CSV dataset and prints the worked statistical analysis.

## 4. Dataset analysis
Dataset: `datasets/topic22_missing_data.csv`. This assignment package uses a reproducible synthetic dataset generated with NumPy seed 4131. It is topic-relevant demonstration data, not a real-world survey or Kaggle download. Synthetic data was used consistently to keep the archive self-contained and avoid licensing/privacy issues.

## 5. Expected statistical output
See `outputs/topic22_analysis.txt` after running the script. Output includes the required topic-specific statistics or model result.

## 6. Interpretation
Interpretation cues and a concise conclusion are included in the analysis output. Use the result with assumptions and limitations stated.

## 7. Visualization
Generated figures, where applicable, are saved in `figures/` with the topic number in the filename.
