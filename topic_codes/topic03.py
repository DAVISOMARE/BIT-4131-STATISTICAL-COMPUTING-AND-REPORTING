"""Topic 03: Probability distributions. Run from project root: python topic_codes/topic03.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic03_probability_distributions.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(3, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic03_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
