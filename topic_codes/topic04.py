"""Topic 04: Sampling distributions and Central Limit Theorem. Run from project root: python topic_codes/topic04.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic04_sampling_clt.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(4, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic04_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
