"""Rerun every CPU analysis from the committed cached logits (no GPU, no model downloads), then rebuild tables.
Order: A5 ablation, A6 XNLI v3, A7 usefulness grid, A8 subsets, A9 predictor, A10 APS, A12 predictor baselines, A14 baselines, tables.
Usage: python scripts/reproduce.py   (about 30 to 60 minutes on one CPU core; outputs go to artifacts/tables and paper/*.tex)
Scoring the logits themselves needs a GPU and local model snapshots: scripts/run_logits.py and scripts/run_logits_xnli.py."""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
STEPS = ["run_a5_ablation", "run_a6_confirm", "run_a7_usefulness", "run_a8_subsets", "run_a9_predictor", "run_a10_aps", "run_a12_predictor", "run_a14_baselines", "run_a15_criteria", "run_a16_roles", "make_tables"]
for s in STEPS:
    print("==", s, flush=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / f"{s}.py")], check=True, cwd=ROOT)
print("done")
