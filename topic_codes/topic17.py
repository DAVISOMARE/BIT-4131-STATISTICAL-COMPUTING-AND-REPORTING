"""Topic 17: Chi-square and categorical data analysis. Run from project root: python topic_codes/topic17.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic17_chi_square_categorical.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(17, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic17_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
