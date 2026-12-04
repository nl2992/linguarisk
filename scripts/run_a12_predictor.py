"""Addendum A12 (docs/protocol_equalbudget_v3.md): bundle-usefulness predictors P0/P1/P3/P4, item-disjoint evaluation. CPU only.
Usage: python scripts/run_a12_predictor.py"""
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

ALPHA, B, SEED = 0.10, 500, 20261206
subs = [list(c) for k in (1, 2, 4) for c in itertools.combinations(range(8), k)]
NEWN = [n for n, _ in NEW_B]
data, masks, tes = [], {}, {}
for bench, m, lg_all, y, langs, order, dev, cal, te in cells():
    if bench not in masks:
        masks[bench] = np.random.default_rng(SEED).random(len(te)) < 0.5  # True: G0 (training targets), False: G1 (held-out targets)
        tes[bench] = te
    assert np.array_equal(tes[bench], te)
    P = softmax(lg_all[:, [langs.index(l) for l in order]])
    s = 1 - P[np.arange(len(y)), :, y]
    acc = (P[dev].argmax(-1) == y[dev][:, None]).mean(0)
    lab = np.concatenate([dev, cal])
    ind, plug, W, M, K = [], [], [], [], []
    for sub in subs:
        q = np.minimum(J.max_score(s[lab][:, sub], ALPHA), 1.0)
        ind.append((((1 - P[te][:, sub]) <= q[None, :, None]).sum(-1) <= 2).all(1))
        qc = np.minimum(J.max_score(s[cal][:, sub], ALPHA), 1.0)
        plug.append((((1 - P[dev][:, sub]) <= qc[None, :, None]).sum(-1) <= 2).all(1).mean())
        W.append(acc[sub].min())
        M.append(acc[sub].mean())
        K.append(len(sub))
    data.append(dict(name=f"{bench} {m}", bench=bench, model=m, ind=np.array(ind).T, plug=np.array(plug), W=np.array(W), M=np.array(M), K=np.array(K), g0=masks[bench]))
MODELS = {"P0": [], "P1": ["W"], "P3": ["M"], "P4": ["plug"]}


def design(d, cols):
    c = [(d["K"] == k).astype(float) for k in (1, 2, 4)]
    return np.column_stack(c + [d[x] for x in cols])


def target(d, g0):
    return d["ind"][d["g0"] == g0].mean(0)


def fit_predict(train, test, cols):
    X = np.vstack([design(d, cols) for d in train])
    t = np.concatenate([target(d, True) for d in train])
    beta = np.linalg.lstsq(X, t, rcond=None)[0]
    return np.clip(design(test, cols) @ beta, 0, 1)


rows = []
rng = np.random.default_rng(SEED + 1)
for i, d in enumerate(data):
    train = [x for j, x in enumerate(data) if j != i and x["model"] not in NEWN]
    preds = {n: fit_predict(train, d, c) for n, c in MODELS.items()}
    ind1 = d["ind"][~d["g0"]]
    bt = [ind1[rng.integers(0, len(ind1), len(ind1))].mean(0) for _ in range(B)]
    t0 = ind1.mean(0)
    for k in (1, 2, 4):
        msk = d["K"] == k
        mae = {n: np.abs(p[msk] - t0[msk]).mean() for n, p in preds.items()}
        mb = {n: np.array([np.abs(p[msk] - t[msk]).mean() for t in bt]) for n, p in preds.items()}
        rec = dict(cell=d["name"], new=d["model"] in NEWN, k=k, **{f"MAE_{n}": mae[n] for n in mae})
        for a, b in (("P1", "P0"), ("P1", "P3"), ("P1", "P4")):
            diff = mb[a] - mb[b]
            rec[f"{a}_vs_{b}"] = mae[a] - mae[b]
            rec[f"{a}_vs_{b}_lo"], rec[f"{a}_vs_{b}_hi"] = np.percentile(diff, 2.5), np.percentile(diff, 97.5)
        rows.append(rec)
o = pd.DataFrame(rows)
o.round(4).to_csv(ROOT / "artifacts/tables/a12_predictor.csv", index=False)
pd.set_option("display.width", 250)
print(o[["cell", "k", "MAE_P0", "MAE_P1", "MAE_P3", "MAE_P4", "P1_vs_P3", "P1_vs_P3_hi", "P1_vs_P4", "P1_vs_P4_hi", "P1_vs_P0", "P1_vs_P0_hi"]].round(3).to_string(index=False))
g = o[o.new & o.k.isin([2, 4])]
ok = bool(((g.P1_vs_P3_hi < 0) & (g.P1_vs_P4_hi < 0)).all())
print("A12 criterion (P1 beats P3 and P4, CI below zero, sizes 2 and 4, both Granite cells):", ok)
print("P1 beats P0 on Granite cells (CI below zero) sizes 2,4:", bool((g.P1_vs_P0_hi < 0).all()))
