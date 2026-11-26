# Topic 15: Data transformation and normalization

## 1. Theoretical explanation
Standardization, min-max normalization and comparison.

## 2. Mathematical formulation
Z-score: z=(x−μ)/σ. Min-max scaling: x′=(x−min x)/(max x−min x). Scaling changes units/range, not information by itself.

## 3. Worked example and implementation
Run `python topic_codes/topic15.py` from the project root. The script reads its own CSV dataset and prints the worked statistical analysis.

## 4. Dataset analysis
Dataset: `datasets/topic15_transformation_normalization.csv`. This assignment package uses a reproducible synthetic dataset generated with NumPy seed 4131. It is topic-relevant demonstration data, not a real-world survey or Kaggle download. Synthetic data was used consistently to keep the archive self-contained and avoid licensing/privacy issues.

## 5. Expected statistical output
See `outputs/topic15_analysis.txt` after running the script. Output includes the required topic-specific statistics or model result.

## 6. Interpretation
Interpretation cues and a concise conclusion are included in the analysis output. Use the result with assumptions and limitations stated.

## 7. Visualization
Generated figures, where applicable, are saved in `figures/` with the topic number in the filename.
