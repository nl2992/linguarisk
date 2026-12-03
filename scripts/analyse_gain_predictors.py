"""Gain-predictor analysis pre-declared in docs/protocol_equalbudget_v3.md. Descriptive only.
Cells: (benchmark, model) with an eb_v2 raw CSV. g = size(M2)/size(B4) - 1 at L=8, N=400, alpha=0.10.
Predictors from cached logits: acc SD, mean sharpness, SD of sharpness, mean pairwise corr of per-item nonconformity.
Usage: python scripts/analyse_gain_predictors.py  (reads artifacts/logits and artifacts/tables)"""
import pathlib
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = pathlib.Path(__file__).resolve().parents[1]
CELLS = [  # (benchmark, model label, logits file, raw csv tag)
    ("belebele", "Qwen2.5-3B", "Qwen2.5-3B-Instruct.npz", "qwen3b"),
    ("belebele", "Qwen2.5-1.5B", "Qwen2.5-1.5B-Instruct.npz", "qwen1p5b"),
    ("belebele", "Qwen3-1.7B", "Qwen3-1.7B.npz", "qwen3_1p7b"),
    ("xnli", "Qwen2.5-3B", "xnli_Qwen2.5-3B-Instruct.npz", "xnli_qwen3b"),
    ("xnli", "Qwen2.5-1.5B", "xnli_Qwen2.5-1.5B-Instruct.npz", "xnli_qwen1p5b"),
    ("xnli", "Qwen3-1.7B", "xnli_Qwen3-1.7B.npz", "xnli_qwen3_1p7b"),
    ("belebele", "SmolLM3-3B", "SmolLM3-3B.npz", "smollm3"),
    ("xnli", "SmolLM3-3B", "xnli_SmolLM3-3B.npz", "xnli_smollm3"),
]
rows = []
for bench, model, lf, tag in CELLS:
    lp, rp = ROOT / "artifacts/logits" / lf, ROOT / f"artifacts/tables/eb_v2_raw_{tag}_pfix.csv"
    if not (lp.exists() and rp.exists()):
        continue
    z = np.load(lp)
    lg = z["logits"].astype(float)
    p = np.exp(lg - lg.max(-1, keepdims=True)); p /= p.sum(-1, keepdims=True)
    y = z["y"]
    acc = (p.argmax(-1) == y[:, None]).mean(0)
    sharp = p.max(-1).mean(0)
    s = 1 - p[np.arange(len(y)), :, y]
    c = np.corrcoef(s.T); off = c[np.triu_indices_from(c, 1)]
    df = pd.read_csv(rp)
    d = df[(df.nlang == 8) & (df.N == 400) & (df.alpha == 0.10)].groupby("method")["size"].mean()
    rows.append(dict(bench=bench, model=model, g_vs_B4=d["M2"] / d["B4"] - 1, g_vs_best=d["M2"] / min(d["B6"], d["B8_SCO"], d["CL"]) - 1,
                     acc_sd=acc.std(), sharp_mean=sharp.mean(), sharp_sd=sharp.std(), score_corr=off.mean()))
t = pd.DataFrame(rows)
print(t.round(3).to_string(index=False))
if len(t) >= 4:
    for c_ in ["acc_sd", "sharp_mean", "sharp_sd", "score_corr"]:
        r = spearmanr(t[c_], t.g_vs_B4)
        print(f"Spearman g_vs_B4 ~ {c_}: rho={r.statistic:.2f} (n={len(t)} cells; descriptive only)")
t.to_csv(ROOT / "artifacts/tables/gain_predictors.csv", index=False)
