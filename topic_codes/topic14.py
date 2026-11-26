"""Topic 14: Statistical data visualization. Run from project root: python topic_codes/topic14.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic14_visualization.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(14, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic14_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
