"""Topic 13: Time-series analysis. Run from project root: python topic_codes/topic13.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic13_time_series.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(13, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic13_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
