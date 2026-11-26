"""Topic 18: Logistic regression. Run from project root: python topic_codes/topic18.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic18_logistic_regression.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(18, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic18_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
