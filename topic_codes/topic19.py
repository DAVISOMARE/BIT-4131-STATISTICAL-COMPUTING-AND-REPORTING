"""Topic 19: Non-parametric statistical methods. Run from project root: python topic_codes/topic19.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic19_nonparametric.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(19, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic19_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
