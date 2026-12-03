"""Protocol EB-v2 (docs/protocol_equalbudget_v2.md): real-logit equal-budget joint conformal comparison. CPU only.
Usage: OPENBLAS_NUM_THREADS=1 python scripts/run_eb_v2.py --logits artifacts/logits/Qwen2.5-3B-Instruct.npz --tag qwen3b
"""
import argparse
import json
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from linguarisk.data.synthetic import mean_total_size  # noqa: E402
from linguarisk.methods import joint as J  # noqa: E402

METHODS = ["B3", "B4", "B6", "B8_SCO", "CL", "M2", "B9"]
L4 = ["eng_Latn", "fra_Latn", "hin_Deva", "swh_Latn"]
L4X = ["en", "fr", "hi", "sw"]
G = {}


def init(path, langs_sel, half=None, splits="belebele_v1.json", tscale=None):
    z = np.load(path)
    lg = z["logits"].astype(np.float64)
    langs = list(z["langs"])
    idx = [langs.index(l) for l in langs_sel]
    lg = lg[:, idx]
    e = np.exp(lg - lg.max(-1, keepdims=True))
    G["p"] = e / e.sum(-1, keepdims=True)
    G["y"] = z["y"]
    G["lg"] = lg.copy()
    if tscale is not None:  # Addendum A1: per-language temperature fitted on passages with id % 3 == 0; evaluation uses the rest
        from scipy.optimize import minimize_scalar
        pid0 = np.array(json.loads((ROOT / "data/splits" / splits).read_text())["pass_id"])
        fit = pid0 % 3 == 0
        y0 = z["y"]
        if tscale == "fit":
            for j in range(lg.shape[1]):
                def nll(logT, j=j):
                    t = np.exp(logT); u = lg[fit, j] / t; u = u - u.max(-1, keepdims=True)
                    return -(u[np.arange(fit.sum()), y0[fit]] - np.log(np.exp(u).sum(-1))).mean()
                T = np.exp(minimize_scalar(nll, bounds=(-3, 4), method="bounded").x)
                lg[:, j] = lg[:, j] / T
            e = np.exp(lg - lg.max(-1, keepdims=True))
            G["p"] = e / e.sum(-1, keepdims=True)
        keep = ~fit
        G["p"], G["y"], G["lg"] = G["p"][keep], G["y"][keep], G["lg"][keep]
        G["keep"] = keep
    G["pass"] = np.array(json.loads((ROOT / "data/splits" / splits).read_text())["pass_id"])
    if tscale is not None:
        G["pass"] = G["pass"][G["keep"]]
    if half is not None:  # split-half replication: keep passages with id % 2 == half
        k = G["pass"] % 2 == half
        G["p"], G["y"], G["pass"], G["lg"] = G["p"][k], G["y"][k], G["pass"][k], G["lg"][k]


def one(args):
    rep, N, alpha, nlang = args
    p_all, y_all, pid = G["p"], G["y"], G["pass"]
    rng = np.random.default_rng(rep)
    ups = rng.permutation(np.unique(pid))
    ntest = int(round(0.3 * len(ups)))
    test_p, pool_p = set(ups[-ntest:]), ups[:-ntest]
    te = np.where(np.isin(pid, list(test_p)))[0]
    # dev/calibration split by whole passages (fix 2026-12-03: earlier runs split lab by row position, so a two-question
    # passage could straddle dev and calibration). Dev takes whole passages until it holds >= N//2 rows; the rest go to
    # calibration; total labelled rows are capped at N (the last passage may be truncated, inside calibration).
    nd = N // 2
    dev_rows, cal_rows = [], []
    for q in pool_p:
        rows = np.where(pid == q)[0].tolist()
        if len(dev_rows) < nd:
            dev_rows.extend(rows)
        else:
            cal_rows.extend(rows)
        if len(dev_rows) + len(cal_rows) >= N:
            break
    dev = np.array(dev_rows)
    cal = np.array(cal_rows[: max(N - len(dev), 0)])
    lab = np.concatenate([dev, cal])
    P, Y = p_all, y_all
    s = 1 - P[np.arange(len(Y)), :, Y]
    q = {}
    q["B3"] = J.bonferroni(s[lab], alpha)
    q["B4"] = J.max_score(s[lab], alpha)
    q["B8_SCO"] = J.sco(s[lab], alpha)
    q["B6"] = J.max_score(s[cal], alpha, np.quantile(s[dev], 0.9, axis=0) + 1e-9)
    q["CL"] = J.max_score(s[cal], alpha, J.cleaveland_weights(s[dev], alpha, restarts=3, seed=rep))
    q["M2"] = J.max_score(s[cal], alpha, J.optimise_scales_sizefn(s[dev], lambda qq: mean_total_size(P[dev], qq), alpha))
    # B9: per-language temperature fitted on dev (equal budget), then plain max-score on cal with rescaled probabilities
    from scipy.optimize import minimize_scalar
    lg = G["lg"]; Ts = np.ones(lg.shape[1])
    for j in range(lg.shape[1]):
        def nll(logT, j=j):
            u = lg[dev, j] / np.exp(logT); u = u - u.max(-1, keepdims=True)
            return -(u[np.arange(len(dev)), Y[dev]] - np.log(np.exp(u).sum(-1))).mean()
        Ts[j] = np.exp(minimize_scalar(nll, bounds=(-3, 4), method="bounded").x)
    u = lg / Ts[None, :, None]; u = np.exp(u - u.max(-1, keepdims=True)); P9 = u / u.sum(-1, keepdims=True)
    s9 = 1 - P9[np.arange(len(Y)), :, Y]
    q["B9"] = J.max_score(s9[cal], alpha)
    rows = []
    for m in METHODS:
        if m == "B9":
            qq = np.minimum(q[m], 1.0)
            empty = float((((1 - P9[te]) <= qq[None, :, None]).sum(-1) == 0).mean())
            rows.append(dict(nlang=nlang, N=N, alpha=alpha, rep=rep, method=m, joint_cov=J.simultaneous_cov(s9[te], qq),
                             worst_lang_cov=J.lang_cov(s9[te], qq).min(), size=mean_total_size(P9[te], qq), empty_rate=empty))
            continue
        qq = np.minimum(q[m], 1.0)
        empty = float((((1 - P[te]) <= qq[None, :, None]).sum(-1) == 0).mean())
        rows.append(dict(nlang=nlang, N=N, alpha=alpha, rep=rep, method=m, joint_cov=J.simultaneous_cov(s[te], qq),
                         worst_lang_cov=J.lang_cov(s[te], qq).min(), size=mean_total_size(P[te], qq), empty_rate=empty))
    return rows


def decide(df, margin=0.03, B=10000, seed=1):
    out, rng = [], np.random.default_rng(seed)
    for (nl, N, al), g in df.groupby(["nlang", "N", "alpha"]):
        cov = g.groupby("method").joint_cov.mean()
        valid = [m for m in ["B6", "B8_SCO", "CL", "B9"] if cov[m] >= 1 - al - 0.01]
        if not valid or cov["M2"] < 1 - al - 0.01:
            out.append(dict(nlang=nl, N=N, alpha=al, best=None, outcome="invalid", M2_cov=cov["M2"])); continue
        sz = g.pivot(index="rep", columns="method", values="size")
        best = min(valid, key=lambda m: sz[m].mean())
        d = ((sz["M2"] - sz[best]) / sz[best]).to_numpy()
        bs = d[rng.integers(0, len(d), size=(B, len(d)))].mean(1)
        lo, hi = np.percentile(bs, [2.5, 97.5]); rel = d.mean()
        oc = "win" if (rel <= -margin and hi < 0) else "loss" if (rel >= margin and lo > 0) else "equiv" if (lo >= -margin and hi <= margin) else "inconclusive"
        out.append(dict(nlang=nl, N=N, alpha=al, best=best, rel=rel, lo=lo, hi=hi, outcome=oc, M2_cov=cov["M2"],
                        sizes={m: round(float(sz[m].mean()), 3) for m in METHODS}))
    return pd.DataFrame(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--logits", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--splits", default="belebele_v1.json")
    ap.add_argument("--tscale", default=None, choices=[None, "raw", "fit"], help="Addendum A1: raw = evaluate on id%3!=0 only, fit = same with per-language temperature")
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--half", type=int, default=None, help="split-half replication (0 or 1); uses N=200 only")
    a = ap.parse_args()
    z = np.load(a.logits)
    allrows = []
    for nlang, sel in [(8, list(z["langs"])), (4, L4X if "xnli" in a.splits else L4)]:
        jobs = [(r, N, al, nlang) for N, al in ([(400, 0.10), (200, 0.10), (400, 0.20)] if a.half is None else [(200, 0.10)]) for r in range(a.reps)]
        with ProcessPoolExecutor(a.workers, initializer=init, initargs=(a.logits, sel, a.half, a.splits, a.tscale)) as ex:
            allrows += [r for ch in ex.map(one, jobs, chunksize=4) for r in ch]
    df = pd.DataFrame(allrows)
    d = ROOT / "artifacts/tables"
    df.to_csv(d / f"eb_v2_raw_{a.tag}{"" if a.half is None else f"_half{a.half}"}{"" if a.tscale is None else "_T" + a.tscale}.csv", index=False)
    dec = decide(df)
    dec.to_csv(d / f"eb_v2_decision_{a.tag}{"" if a.half is None else f"_half{a.half}"}{"" if a.tscale is None else "_T" + a.tscale}.csv", index=False)
    print(df.groupby(["nlang", "N", "alpha", "method"])[["joint_cov", "worst_lang_cov", "size"]].mean().round(3).to_string())
    print(dec.to_string())
