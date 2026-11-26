"""Topic 02: Probability and conditional probability. Run from project root: python topic_codes/topic02.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic02_probability_conditional.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(2, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic02_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
