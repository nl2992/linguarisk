"""Addendum A15 (docs/protocol_equalbudget_v3.md): sensitivity of the usefulness criterion. CPU only.
L=8, alpha 0.10, arms PL and B4, 14 independent-unit cells, 200 refit bootstraps within roles (seed 15).
c1: <=2 options in every language; c2: <=2 in at least 6 of 8 languages; c3: every language pruned at least one option;
c4: mean over languages of 1[n<=2]; c5: mean normalised pruning (K-n)/(K-1). Pair bundles (L=2, all 28 pairs): c1 only (c2 undefined at L=2).
Usage: python scripts/run_a15_criteria.py"""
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
from run_a7_usefulness import cells  # noqa: E402

ALPHA = 0.10
CRIT = ("c1", "c2", "c3", "c4", "c5")


def crit(n, K):
    """n: (items, L) set sizes."""
    return dict(c1=(n <= 2).all(1).mean(), c2=((n <= 2).sum(1) >= 6).mean(), c3=(n < K).all(1).mean(),
                c4=(n <= 2).mean(), c5=((K - n) / (K - 1)).mean())


def evaluate(lg, y, dev, cal, te):
    n = len(y)
    P = softmax(lg)
    s = 1 - P[np.arange(n), :, y]
    lab = np.concatenate([dev, cal])
    K = P.shape[-1]
    out = {}
    for arm, q in (("PL", J.per_language(s[lab], ALPHA)), ("B4", J.max_score(s[lab], ALPHA))):
        q = np.minimum(q, 1.0)
        sets = ((1 - P[te]) <= q[None, :, None]).sum(-1)
        out[arm] = crit(sets, K)
    return out, P, s


def pairs_c1(lg, y, dev, cal, te):
    """c1 averaged over all language pairs, B4 recalibrated per pair."""
    n = len(y)
    P = softmax(lg)
    s = 1 - P[np.arange(n), :, y]
    lab = np.concatenate([dev, cal])
    vals = []
    for i, j in itertools.combinations(range(lg.shape[1]), 2):
        q = np.minimum(J.max_score(s[lab][:, [i, j]], ALPHA), 1.0)
        sets = ((1 - P[te][:, [i, j]]) <= q[None, :, None]).sum(-1)
        vals.append((sets <= 2).all(1).mean())
    return float(np.mean(vals))


if __name__ == "__main__":
    rows = []
    for bench, m, lg_all, y, langs, order, dev, cal, te in cells():
        lg = lg_all[:, [langs.index(l) for l in order]]
        base, _, _ = evaluate(lg, y, dev, cal, te)
        rng = np.random.default_rng(15)
        bs = {a: {c: [] for c in CRIT} for a in base}
        for _ in range(200):
            r, _, _ = evaluate(lg, y, rng.choice(dev, len(dev)), rng.choice(cal, len(cal)), rng.choice(te, len(te)))
            for a in r:
                for c in CRIT:
                    bs[a][c].append(r[a][c])
        for a in base:
            for c in CRIT:
                rows.append(dict(bench=bench, model=m, arm=a, crit=c, value=base[a][c], lo=np.percentile(bs[a][c], 2.5), hi=np.percentile(bs[a][c], 97.5)))
        rows.append(dict(bench=bench, model=m, arm="B4", crit="c1_pairs", value=pairs_c1(lg, y, dev, cal, te), lo=np.nan, hi=np.nan))
        print(bench, m, "done", flush=True)
    d = pd.DataFrame(rows).round(4)
    d.to_csv(ROOT / "artifacts/tables/a15_criteria.csv", index=False)
    med = d.groupby(["arm", "crit"])["value"].agg(["min", "median", "max"]).round(3)
    print(med.to_string())
    med["verdict"] = np.where(med["median"] < 0.20, "rarely meets", np.where(med["median"] >= 0.50, "informative", "no verdict"))
    med.to_csv(ROOT / "artifacts/tables/a15_summary.csv")
    print(med["verdict"].to_string())
