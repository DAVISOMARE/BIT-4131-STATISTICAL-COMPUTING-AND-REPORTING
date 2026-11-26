"""Topic 15: Data transformation and normalization. Run from project root: python topic_codes/topic15.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic15_transformation_normalization.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(15, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic15_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
