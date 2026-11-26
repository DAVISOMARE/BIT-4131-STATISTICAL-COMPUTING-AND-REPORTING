"""Topic 06: Hypothesis testing. Run from project root: python topic_codes/topic06.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic06_hypothesis_testing.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(6, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic06_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
