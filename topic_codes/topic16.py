"""Topic 16: ANOVA and experimental design. Run from project root: python topic_codes/topic16.py"""
from pathlib import Path
from analysis_runner import run

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "topic16_anova_design.csv"
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
results, figures = run(16, str(DATASET), str(ROOT))
print(results)
print("\\nSaved analysis to outputs/topic16_analysis.txt")
print("Figures saved:", *figures, sep="\\n")
