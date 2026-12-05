"""Addendum A16 (docs/protocol_equalbudget_v3.md): role-assignment sensitivity and coverage-aware trade-offs. CPU only.
100 random role re-assignments per cell (same role sizes as the frozen split), L=8, alpha in {0.05, 0.10, 0.20}, arms B3, B4, BS, B9.
Usage: python scripts/run_a16_roles.py [--n 100]"""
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

ALPHAS = (0.05, 0.10, 0.20)


def one(lg, y, dev, cal, te):
    n = len(y)
    P1 = softmax(lg)
    s1 = 1 - P1[np.arange(n), :, y]
    lab = np.concatenate([dev, cal])
    Ts = {"BS": fit_T(lg[dev], y[dev], True), "B9": fit_T(lg[dev], y[dev], False)}
    PT = {k: softmax(lg / T[None, :, None]) for k, T in Ts.items()}
    ST = {k: 1 - PT[k][np.arange(n), :, y] for k in PT}
    rows = []
    for a in ALPHAS:
        qs = {"B3": (P1, s1, J.bonferroni(s1[lab], a)), "B4": (P1, s1, J.max_score(s1[lab], a))}
        for k in PT:
            qs[k] = (PT[k], ST[k], J.max_score(ST[k][cal], a))
        for arm, (P, s, q) in qs.items():
            q = np.minimum(q, 1.0)
            sets = ((1 - P[te]) <= q[None, :, None]).sum(-1)
            rows.append(dict(alpha=a, arm=arm, cov=J.simultaneous_cov(s[te], q), size=float(sets.sum(1).mean()), c1=float((sets <= 2).all(1).mean())))
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100)
    a = ap.parse_args()
    out = []
    for bench, m, lg_all, y, langs, order, dev0, cal0, te0 in cells():
        lg = lg_all[:, [langs.index(l) for l in order]]
        N = len(y)
        nd, nc = len(dev0), len(cal0)
        rng = np.random.default_rng(16)
        for r in range(a.n):
            perm = rng.permutation(N)
            for row in one(lg, y, perm[:nd], perm[nd:nd + nc], perm[nd + nc:]):
                out.append(dict(bench=bench, model=m, rep=r, **row))
        print(bench, m, "done", flush=True)
    d = pd.DataFrame(out)
    d.round(5).to_csv(ROOT / "artifacts/tables/a16_roles_raw.csv", index=False)
    g = d.groupby(["bench", "model", "alpha", "arm"]).agg(cov=("cov", "mean"), cov_lo=("cov", lambda x: np.percentile(x, 2.5)), cov_hi=("cov", lambda x: np.percentile(x, 97.5)),
                                                          size=("size", "mean"), c1=("c1", "mean")).reset_index()
    b4 = g[g.arm == "B4"].set_index(["bench", "model", "alpha"])
    g["rel_vs_B4"] = [(r["size"] / b4.loc[(r.bench, r.model, r.alpha), "size"] - 1) * 100 for _, r in g.iterrows()]
    g["cov_diff_B4"] = [r["cov"] - b4.loc[(r.bench, r.model, r.alpha), "cov"] for _, r in g.iterrows()]
    g["label"] = np.where(g.arm == "B4", "reference", np.where((g.rel_vs_B4 < 0) & (g.cov_diff_B4.abs() <= 0.02), "size gain", np.where(g.rel_vs_B4 < 0, "coverage cost", "larger")))
    g.round(4).to_csv(ROOT / "artifacts/tables/a16_roles.csv", index=False)
    print(g[g.arm != "B4"].groupby(["alpha", "arm", "label"]).size().unstack(fill_value=0))
    c4 = g[(g.arm == "B4") & (g.alpha == 0.10)]
    print("B4 alpha .10 mean cov range", c4["cov"].min().round(3), c4["cov"].max().round(3), "cells outside [.88,.92]:", int(((c4["cov"] < 0.88) | (c4["cov"] > 0.92)).sum()), "of", len(c4))
    print(c4[["bench", "model", "cov", "cov_lo", "cov_hi", "c1"]].round(3).to_string(index=False))
