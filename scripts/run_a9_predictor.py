"""Addendum A9: held-out prediction of bundle usefulness (leave-one-cell-out OLS). CPU only."""
import itertools
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from linguarisk.methods import joint as J  # noqa: E402
from run_a5_ablation import softmax  # noqa: E402
from run_a7_usefulness import NEW_B, cells  # noqa: E402

ALPHA, B = 0.10, 500
subs = [list(c) for k in (1, 2, 4) for c in itertools.combinations(range(8), k)]
data = []  # per cell: dict with X (W,R,k), ind (n_test x n_sub) bool at most two options in all languages
for bench, m, lg_all, y, langs, order, dev, cal, te in cells():
    lg = lg_all[:, [langs.index(l) for l in order]]
    P = softmax(lg)
    s = 1 - P[np.arange(len(y)), :, y]
    acc = (P[dev].argmax(-1) == y[dev][:, None]).mean(0)
    lab = np.concatenate([dev, cal])
    ind, W, R, K = [], [], [], []
    for sub in subs:
        q = np.minimum(J.max_score(s[lab][:, sub], ALPHA), 1.0)
        n = ((1 - P[te][:, sub]) <= q[None, :, None]).sum(-1)
        ind.append((n <= 2).all(1))
        W.append(acc[sub].min())
        k = len(sub)
        R.append(np.corrcoef(s[dev][:, sub].T)[np.triu_indices(k, 1)].mean() if k > 1 else 0.0)
        K.append(k)
    data.append(dict(name=f"{bench} {m}", ind=np.array(ind).T, W=np.array(W), R=np.array(R), K=np.array(K)))


def design(d, cols):
    ks = (1, 2, 4)
    cols_ = [(d["K"] == k).astype(float) for k in ks]
    if "W" in cols:
        cols_.append(d["W"])
    if "R" in cols:
        cols_.append(d["R"])
    return np.column_stack(cols_)


def fit_predict(train, test, cols):
    X = np.vstack([design(d, cols) for d in train])
    t = np.concatenate([d["ind"].mean(0) for d in train])
    beta = np.linalg.lstsq(X, t, rcond=None)[0]
    return np.clip(design(test, cols) @ beta, 0, 1), beta


rows = []
rng = np.random.default_rng(11)
for i, d in enumerate(data):
    train = [x for j, x in enumerate(data) if j != i and not any(n in x["name"] for n, _ in NEW_B)]
    preds = {name: fit_predict(train, d, cols)[0] for name, cols in (("P0", ""), ("P1", "W"), ("P2", "WR"))}
    n_items = d["ind"].shape[0]
    mae_b = {k: {p: [] for p in preds} for k in (1, 2, 4)}
    for _ in range(B):
        t = d["ind"][rng.integers(0, n_items, n_items)].mean(0)
        for k in (1, 2, 4):
            msk = d["K"] == k
            for p in preds:
                mae_b[k][p].append(np.abs(preds[p][msk] - t[msk]).mean())
    t0 = d["ind"].mean(0)
    for k in (1, 2, 4):
        msk = d["K"] == k
        rec = dict(cell=d["name"], k=k)
        for p in preds:
            rec[f"MAE_{p}"] = np.abs(preds[p][msk] - t0[msk]).mean()
        for p in ("P1", "P2"):
            diff = np.array(mae_b[k][p]) - np.array(mae_b[k]["P0"])
            rec[f"diff_{p}_vs_P0"] = rec[f"MAE_{p}"] - rec["MAE_P0"]
            rec[f"lo_{p}"], rec[f"hi_{p}"] = np.percentile(diff, 2.5), np.percentile(diff, 97.5)
        rows.append(rec)
o = pd.DataFrame(rows)
o.round(4).to_csv(ROOT / "artifacts/tables/a9_predictor.csv", index=False)
print(o.round(3).to_string(index=False))
for p in ("P1", "P2"):
    for k in (1, 2, 4):
        g = o[o.k == k]
        print(p, "size", k, "cells with CI below zero:", int((g[f"hi_{p}"] < 0).sum()), "of", len(g))
