"""Topic 01: Measures of central tendency and dispersion. Run from project root: python topic_codes/topic01.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic01_central_tendency_dispersion.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(1, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic01_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
