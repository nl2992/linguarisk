"""Addendum A6 analysis (docs/protocol_equalbudget_v3.md): untouched XNLI v3 confirmation, one hypothesis per premise.
400 labelled (200 dev + 200 cal), 400 test; B4 and B3 use all 400 labelled; BS and B9 use dev/cal. 1,000 refit bootstraps within roles. CPU only.
Usage: python scripts/run_a6_confirm.py"""
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from linguarisk.data.synthetic import mean_total_size  # noqa: E402
from linguarisk.methods import joint as J  # noqa: E402
from run_a5_ablation import fit_T, holm, softmax  # noqa: E402

SEED, B, GRID = 20261205, 1000, (0.05, 0.10, 0.20)
MODELS = [("Qwen3-1.7B", "xnli3_Qwen3-1.7B"), ("SmolLM3-3B", "xnli3_SmolLM3-3B"), ("Granite-3.3-2B", "xnli3_granite-3.3-2b-instruct"), ("Phi-4-mini (NF4)", "xnli3_Phi-4-mini-instruct-nf4"), ("Falcon3-3B (NF4)", "xnli3_Falcon3-3B-Instruct-nf4"), ("Llama-3.1-8B (NF4)", "xnli3_Llama-3.1-8B-Instruct-nf4")]


def metrics(P, s, q, te, y):
    sets = (1 - P[te]) <= q[None, :, None]
    n_opt = sets.sum(-1)  # (items, L)
    return dict(size=mean_total_size(P[te], q), cov=J.simultaneous_cov(s[te], q), opts_removed=float((P.shape[-1] - n_opt).mean()),
                full_set=float((n_opt == P.shape[-1]).mean()), le2_all=float((n_opt <= 2).all(1).mean()))


def arms(lg, y, dev, cal, te, alpha):
    out = {}
    P1 = softmax(lg)
    s1 = 1 - P1[np.arange(len(y)), :, y]
    lab = np.concatenate([dev, cal])
    out["B4"] = metrics(P1, s1, np.minimum(J.max_score(s1[lab], alpha), 1.0), te, y)
    out["B3"] = metrics(P1, s1, np.minimum(J.bonferroni(s1[lab], alpha), 1.0), te, y)
    for arm, shared in (("BS", True), ("B9", False)):
        T = fit_T(lg[dev], y[dev], shared)
        P = softmax(lg / T[None, :, None])
        s = 1 - P[np.arange(len(y)), :, y]
        out[arm] = metrics(P, s, np.minimum(J.max_score(s[cal], alpha), 1.0), te, y)
    return out


def main():
    rows, prim = [], []
    for model, tag in MODELS:
        p = ROOT / f"artifacts/logits/{tag}.npz"
        if not p.exists():
            print("missing", p)
            continue
        z = np.load(p)
        lg, y = z["logits"].astype(np.float64), z["y"]
        perm = np.random.default_rng(SEED).permutation(len(y))
        dev, cal, te = perm[:200], perm[200:400], perm[400:]
        for alpha in GRID:
            for arm, m in arms(lg, y, dev, cal, te, alpha).items():
                rows.append(dict(model=model, alpha=alpha, arm=arm, **m))
        rng = np.random.default_rng(SEED + 1)
        bs = {a: [] for a in ("B4", "BS", "B9")}
        for _ in range(B):
            r = arms(lg, y, rng.choice(dev, 200), rng.choice(cal, 200), rng.choice(te, len(te)), 0.10)
            for a in bs:
                bs[a].append((r[a]["size"], r[a]["cov"]))
        b = {a: np.array(v) for a, v in bs.items()}
        d4 = (b["B9"][:, 0] / b["B4"][:, 0] - 1) * 100
        ds = (b["B9"][:, 0] / b["BS"][:, 0] - 1) * 100
        base = {r["arm"]: r for r in rows if r["model"] == model and r["alpha"] == 0.10}
        prim.append(dict(model=model, B9_vs_B4=(base["B9"]["size"] / base["B4"]["size"] - 1) * 100, lo=np.percentile(d4, 2.5), hi=np.percentile(d4, 97.5), p_vs_B4=float((d4 >= 0).mean()),
                         B9_vs_BS=(base["B9"]["size"] / base["BS"]["size"] - 1) * 100, lo_s=np.percentile(ds, 2.5), hi_s=np.percentile(ds, 97.5), p_vs_BS=float((ds >= 0).mean()),
                         cov_B4=base["B4"]["cov"], cov_B9=base["B9"]["cov"], cov_B9_lo=np.percentile(b["B9"][:, 1], 2.5), cov_B9_hi=np.percentile(b["B9"][:, 1], 97.5)))
    pd.DataFrame(rows).round(4).to_csv(ROOT / "artifacts/tables/a6_grid.csv", index=False)
    pr = pd.DataFrame(prim)
    if len(pr):
        ps = np.concatenate([pr.p_vs_B4.values, pr.p_vs_BS.values])
        rej = holm(ps)
        pr["holm_vs_B4"], pr["holm_vs_BS"] = rej[:len(pr)], rej[len(pr):]
        pr["reduction_gt3"] = pr.holm_vs_B4 & (pr.B9_vs_B4 < -3)
        pr.round(4).to_csv(ROOT / "artifacts/tables/a6_primary.csv", index=False)
        print(pr.round(2).to_string(index=False))
        print(pd.DataFrame(rows)[lambda d: d.alpha == 0.10].round(3).to_string(index=False))


if __name__ == "__main__":
    main()
