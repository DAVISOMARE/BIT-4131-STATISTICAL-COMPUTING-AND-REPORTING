"""Topic 09: Matrix algebra in statistics. Run from project root: python topic_codes/topic09.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic09_matrix_algebra.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(9, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic09_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
