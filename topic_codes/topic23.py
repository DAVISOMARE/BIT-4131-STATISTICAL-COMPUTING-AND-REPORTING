"""Topic 23: Statistical reporting and reproducible analysis. Run from project root: python topic_codes/topic23.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic23_reproducible_reporting.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(23, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic23_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
