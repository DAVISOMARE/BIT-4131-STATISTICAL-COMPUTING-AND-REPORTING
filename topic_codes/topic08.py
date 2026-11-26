"""Topic 08: Linear regression and least squares. Run from project root: python topic_codes/topic08.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic08_linear_regression.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(8, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic08_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
