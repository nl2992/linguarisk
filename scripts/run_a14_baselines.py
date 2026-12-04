"""Addendum A14 (docs/protocol_equalbudget_v3.md): full equal-budget baseline comparison on independent units. CPU only.
Arms B3, B4, B6, B8_SCO, CL, M2, BS, B9 at L=8, alpha 0.10; 200 refit bootstraps within roles.
Usage: python scripts/run_a14_baselines.py [--boot 200]"""
import argparse
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from linguarisk.data.synthetic import mean_total_size  # noqa: E402
from linguarisk.methods import joint as J  # noqa: E402
from run_a5_ablation import fit_T, softmax  # noqa: E402
from run_a7_usefulness import cells  # noqa: E402

ALPHA = 0.10
ARMS = ["B3", "B4", "B6", "B8_SCO", "CL", "M2", "BS", "B9"]


def evaluate(lg, y, dev, cal, te, seed):
    n = len(y)
    P1 = softmax(lg)
    s1 = 1 - P1[np.arange(n), :, y]
    lab = np.concatenate([dev, cal])
    q = {"B3": J.bonferroni(s1[lab], ALPHA), "B4": J.max_score(s1[lab], ALPHA), "B8_SCO": J.sco(s1[lab], ALPHA),
         "B6": J.max_score(s1[cal], ALPHA, np.quantile(s1[dev], 0.9, axis=0) + 1e-9),
         "CL": J.max_score(s1[cal], ALPHA, J.cleaveland_weights(s1[dev], ALPHA, restarts=3, seed=seed)),
         "M2": J.max_score(s1[cal], ALPHA, J.optimise_scales_sizefn(s1[dev], lambda qq: mean_total_size(P1[dev], qq), ALPHA))}
    out = {}
    for a, qq in q.items():
        qq = np.minimum(qq, 1.0)
        out[a] = (mean_total_size(P1[te], qq), J.simultaneous_cov(s1[te], qq))
    for a, shared in (("BS", True), ("B9", False)):
        T = fit_T(lg[dev], y[dev], shared)
        P = softmax(lg / T[None, :, None])
        s = 1 - P[np.arange(n), :, y]
        qq = np.minimum(J.max_score(s[cal], ALPHA), 1.0)
        out[a] = (mean_total_size(P[te], qq), J.simultaneous_cov(s[te], qq))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--boot", type=int, default=200)
    a = ap.parse_args()
    rows = []
    for bench, m, lg_all, y, langs, order, dev, cal, te in cells():
        lg = lg_all[:, [langs.index(l) for l in order]]
        base = evaluate(lg, y, dev, cal, te, 0)
        rng = np.random.default_rng(14)
        bs = {k: [] for k in ARMS}
        for b in range(a.boot):
            r = evaluate(lg, y, rng.choice(dev, len(dev)), rng.choice(cal, len(cal)), rng.choice(te, len(te)), b)
            for k in ARMS:
                bs[k].append(r[k])
        bs = {k: np.array(v) for k, v in bs.items()}
        for k in ARMS:
            rel = (bs[k][:, 0] / bs["B4"][:, 0] - 1) * 100
            rows.append(dict(bench=bench, model=m, arm=k, size=base[k][0], cov=base[k][1], rel_vs_B4=(base[k][0] / base["B4"][0] - 1) * 100,
                             lo=np.percentile(rel, 2.5), hi=np.percentile(rel, 97.5), cov_boot_mean=bs[k][:, 1].mean(), cov_lo=np.percentile(bs[k][:, 1], 2.5),
                             cov_hi=np.percentile(bs[k][:, 1], 97.5), cov_diff_B4=bs[k][:, 1].mean() - bs["B4"][:, 1].mean()))
        print(bench, m, "done", flush=True)
        pd.DataFrame(rows).round(4).to_csv(ROOT / "artifacts/tables/a14_baselines.csv", index=False)
    d = pd.DataFrame(rows)
    d["verdict"] = np.where((d.arm != "B4") & (d.hi < 0) & (d.cov_diff_B4.abs() <= 0.02), "smaller", np.where((d.arm != "B4") & (d.lo > -3) & (d.hi < 3), "indistinguishable", np.where(d.arm == "B4", "reference", "inconclusive")))
    d.round(4).to_csv(ROOT / "artifacts/tables/a14_baselines.csv", index=False)
    print(d.groupby(["arm", "verdict"]).size().unstack(fill_value=0))
