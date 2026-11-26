"""Topic 20: Bootstrap and resampling methods. Run from project root: python topic_codes/topic20.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic20_bootstrap.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(20, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic20_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
