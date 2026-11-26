"""Topic 07: Correlation and covariance. Run from project root: python topic_codes/topic07.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic07_correlation_covariance.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(7, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic07_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
