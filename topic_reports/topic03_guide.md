# Topic 03: Probability distributions

## 1. Theoretical explanation
Fit and examine a gamma distribution; density and histogram.

## 2. Mathematical formulation
Distribution model: X~Gamma(k,θ), E[X]=kθ, Var(X)=kθ²; density f(x)=x^(k−1)e^(−x/θ)/(Γ(k)θᵏ), x>0.

## 3. Worked example and implementation
Run `python topic_codes/topic03.py` from the project root. The script reads its own CSV dataset and prints the worked statistical analysis.

## 4. Dataset analysis
Dataset: `datasets/topic03_probability_distributions.csv`. This assignment package uses a reproducible synthetic dataset generated with NumPy seed 4131. It is topic-relevant demonstration data, not a real-world survey or Kaggle download. Synthetic data was used consistently to keep the archive self-contained and avoid licensing/privacy issues.

## 5. Expected statistical output
See `outputs/topic03_analysis.txt` after running the script. Output includes the required topic-specific statistics or model result.

## 6. Interpretation
Interpretation cues and a concise conclusion are included in the analysis output. Use the result with assumptions and limitations stated.

## 7. Visualization
Generated figures, where applicable, are saved in `figures/` with the topic number in the filename.
