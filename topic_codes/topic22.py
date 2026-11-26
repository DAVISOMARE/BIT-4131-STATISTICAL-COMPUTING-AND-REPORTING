"""Topic 22: Missing-data analysis and imputation. Run from project root: python topic_codes/topic22.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic22_missing_data.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(22, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic22_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
