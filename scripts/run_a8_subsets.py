"""Addendum A8: language-subset map of B4 usefulness on independent units. CPU only. Usage: python scripts/run_a8_subsets.py"""
import itertools
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from linguarisk.methods import joint as J  # noqa: E402
from run_a5_ablation import softmax  # noqa: E402
from run_a7_usefulness import cells, info  # noqa: E402  (module-level run is guarded below)

ALPHA = 0.10
rows = []
for bench, m, lg_all, y, langs, order, dev, cal, te in cells():
    lg = lg_all[:, [langs.index(l) for l in order]]
    P = softmax(lg)
    s = 1 - P[np.arange(len(y)), :, y]
    acc_dev = (P[dev].argmax(-1) == y[dev][:, None]).mean(0)
    lab = np.concatenate([dev, cal])
    for k in (1, 2, 4, 8):
        for sub in itertools.combinations(range(8), k):
            sub = list(sub)
            q = np.minimum(J.max_score(s[lab][:, sub], ALPHA), 1.0)
            r = info(P[:, sub], s[:, sub], q, te)
            c = np.corrcoef(s[dev][:, sub].T)[np.triu_indices(k, 1)].mean() if k > 1 else np.nan
            rows.append(dict(bench=bench, model=m, k=k, langs="+".join(order[i] for i in sub), weakest_dev_acc=acc_dev[sub].min(), dev_corr=c, **r))
    print(bench, m, flush=True)
d = pd.DataFrame(rows)
d.round(4).to_csv(ROOT / "artifacts/tables/a8_subsets.csv", index=False)
out = []
for (bench, m, k), g in d.groupby(["bench", "model", "k"], sort=False):
    rec = dict(bench=bench, model=m, k=k, n=len(g), cov_min=g["cov"].min(), cov_med=g["cov"].median(), cov_max=g["cov"].max(),
               le2_min=g.le2.min(), le2_q1=g.le2.quantile(0.25), le2_med=g.le2.median(), le2_q3=g.le2.quantile(0.75), le2_max=g.le2.max(), full_med=g.full.median())
    if k in (2, 4):
        rec["rho_le2_weakest_acc"] = spearmanr(g.le2, g.weakest_dev_acc).statistic
        rec["rho_le2_dev_corr"] = spearmanr(g.le2, g.dev_corr).statistic
    out.append(rec)
o = pd.DataFrame(out)
o.round(3).to_csv(ROOT / "artifacts/tables/a8_summary.csv", index=False)
print(o.round(2).to_string(index=False))
