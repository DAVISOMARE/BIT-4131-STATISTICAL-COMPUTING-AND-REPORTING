"""Topic 11: Numerical optimization. Run from project root: python topic_codes/topic11.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic11_optimization.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(11, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic11_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
