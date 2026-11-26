"""Topic 05: Confidence intervals. Run from project root: python topic_codes/topic05.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic05_confidence_intervals.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(5, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic05_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
