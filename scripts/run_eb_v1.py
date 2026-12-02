"""Protocol EB-v1 (docs/protocol_equalbudget_v1.md): equal-total-budget joint conformal comparison. SYNTHETIC, CPU only.
Usage: python scripts/run_eb_v1.py --N 400 --devfrac 0.5 --alpha 0.10 --reps 100 --tag primary
"""
import argparse
import itertools
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from linguarisk.data.synthetic import generate, mean_total_size, scores  # noqa: E402
from linguarisk.methods import joint as J  # noqa: E402

TEST_N = 2000
PROFILES = {
    "homog": lambda L: (np.full(L, 1.5), np.ones(L)),
    "spread_skill": lambda L: (np.linspace(2.0, 0.2, L), np.ones(L)),
    "spread_noise": lambda L: (np.full(L, 1.2), np.linspace(0.6, 1.8, L)),
    "mixed": lambda L: (np.linspace(2.0, 0.2, L), np.linspace(1.8, 0.6, L)),
}
METHODS = ["B3", "B4", "B6", "B8_SCO", "CL", "M2"]


def one(args):
    L, rho, prof, N, devfrac, alpha, rep, mult = args
    skills, nsd = PROFILES[prof](L)
    skills = skills * mult
    p, y = generate(N + TEST_N, skills, rho, seed=rep, noise_sd=nsd)
    s = scores(p, y)
    lab = np.arange(N)
    te = np.arange(N, N + TEST_N)
    nd = int(round(devfrac * N))
    dev, cal = lab[:nd], lab[nd:]
    q = {}
    q["B3"] = J.bonferroni(s[lab], alpha)
    q["B4"] = J.max_score(s[lab], alpha)
    q["B8_SCO"] = J.sco(s[lab], alpha)
    w6 = np.quantile(s[dev], 0.9, axis=0) + 1e-9
    q["B6"] = J.max_score(s[cal], alpha, w6)
    q["CL"] = J.max_score(s[cal], alpha, J.cleaveland_weights(s[dev], alpha, restarts=3, seed=rep))
    wm = J.optimise_scales_sizefn(s[dev], lambda qq: mean_total_size(p[dev], qq), alpha)
    q["M2"] = J.max_score(s[cal], alpha, wm)
    rows = []
    for m in METHODS:
        qq = np.minimum(q[m], 1.0)
        empty = float((((1 - p[te]) <= qq[None, :, None]).sum(-1) == 0).mean())
        rows.append(dict(L=L, rho=rho, profile=prof, N=N, devfrac=devfrac, alpha=alpha, rep=rep, method=m,
                         joint_cov=J.simultaneous_cov(s[te], qq), worst_lang_cov=J.lang_cov(s[te], qq).min(),
                         size=mean_total_size(p[te], qq), empty_rate=empty))
    return rows


def decide(df, margin=0.03, B=10000, seed=1):
    out = []
    rng = np.random.default_rng(seed)
    for (L, rho, prof), g in df.groupby(["L", "rho", "profile"]):
        cov = g.groupby("method").joint_cov.mean()
        valid = [m for m in ["B6", "B8_SCO", "CL"] if cov[m] >= 1 - g.alpha.iloc[0] - 0.01]
        if not valid or cov["M2"] < 1 - g.alpha.iloc[0] - 0.01:
            out.append(dict(L=L, rho=rho, profile=prof, best=None, rel=np.nan, lo=np.nan, hi=np.nan, outcome="invalid")); continue
        sz = g.pivot(index="rep", columns="method", values="size")
        best = min(valid, key=lambda m: sz[m].mean())
        d = ((sz["M2"] - sz[best]) / sz[best]).to_numpy()           # negative = M2 smaller
        idx = rng.integers(0, len(d), size=(B, len(d)))
        bs = d[idx].mean(1)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        rel = d.mean()
        outcome = "win" if (rel <= -margin and hi < 0) else "loss" if (rel >= margin and lo > 0) else "equiv" if (lo >= -margin and hi <= margin) else "inconclusive"
        out.append(dict(L=L, rho=rho, profile=prof, best=best, rel=rel, lo=lo, hi=hi, outcome=outcome))
    return pd.DataFrame(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=400)
    ap.add_argument("--devfrac", type=float, default=0.5)
    ap.add_argument("--alpha", type=float, default=0.10)
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--tag", default="primary")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--skillmult", type=float, default=1.0)
    a = ap.parse_args()
    jobs = [(L, rho, prof, a.N, a.devfrac, a.alpha, r, a.skillmult) for L, rho, prof in itertools.product([4, 8, 16], [0.0, 0.5, 0.9], PROFILES) for r in range(a.reps)]
    with ProcessPoolExecutor(a.workers) as ex:
        rows = [r for chunk in ex.map(one, jobs, chunksize=4) for r in chunk]
    df = pd.DataFrame(rows)
    d = ROOT / "artifacts/tables"
    d.mkdir(parents=True, exist_ok=True)
    df.to_csv(d / f"eb_v1_raw_{tag if (tag := a.tag) else 'x'}.csv", index=False)
    dec = decide(df)
    dec.to_csv(d / f"eb_v1_decision_{a.tag}.csv", index=False)
    print(df.groupby("method")[["joint_cov", "worst_lang_cov", "size"]].mean().round(3).to_string())
    print(dec.outcome.value_counts().to_string())
    print(dec.round(3).to_string())
