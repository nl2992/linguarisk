"""Addendum A5 (docs/protocol_equalbudget_v3.md): independent-unit ablation, B4 vs shared temperature (BS) vs per-language temperature (B9).
One item per passage/premise (label-blind seeded draw), N=200 = 100 dev + 100 cal, rest test, L=8, alpha=0.10. CPU only.
Usage: python scripts/run_a5_ablation.py"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from linguarisk.data.synthetic import mean_total_size  # noqa: E402
from linguarisk.methods import joint as J  # noqa: E402

ALPHA, NDEV, NCAL, B, SEED = 0.10, 100, 100, 1000, 20261204
CELLS = [("Belebele", "Qwen2.5-3B", "Qwen2.5-3B-Instruct", "belebele_v1.json"), ("Belebele", "Qwen2.5-1.5B", "Qwen2.5-1.5B-Instruct", "belebele_v1.json"),
         ("Belebele", "Qwen3-1.7B", "Qwen3-1.7B", "belebele_v1.json"), ("Belebele", "SmolLM3-3B", "SmolLM3-3B", "belebele_v1.json"),
         ("Belebele", "Granite-3.3-2B", "granite-3.3-2b-instruct", "belebele_v1.json"),
         ("Belebele", "Phi-4-mini (NF4)", "Phi-4-mini-instruct-nf4", "belebele_v1.json"), ("Belebele", "Falcon3-3B (NF4)", "Falcon3-3B-Instruct-nf4", "belebele_v1.json"),
         ("Belebele", "Llama-3.1-8B (NF4)", "Llama-3.1-8B-Instruct-nf4", "belebele_v1.json"),
         ("XNLI", "Qwen2.5-3B", "xnli_Qwen2.5-3B-Instruct", "xnli_v1.json"), ("XNLI", "Qwen2.5-1.5B", "xnli_Qwen2.5-1.5B-Instruct", "xnli_v1.json"),
         ("XNLI", "Qwen3-1.7B", "xnli_Qwen3-1.7B", "xnli_v1.json"), ("XNLI", "SmolLM3-3B", "xnli_SmolLM3-3B", "xnli_v1.json"),
         ("XNLI fresh", "Qwen2.5-3B", "xnli2_Qwen2.5-3B-Instruct", "xnli_v2.json"), ("XNLI fresh", "Qwen2.5-1.5B", "xnli2_Qwen2.5-1.5B-Instruct", "xnli_v2.json"),
         ("XNLI fresh", "Qwen3-1.7B", "xnli2_Qwen3-1.7B", "xnli_v2.json")]


def softmax(u):
    e = np.exp(u - u.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def fit_T(lg, y, shared):
    """lg (n,L,K), y (n,). Returns T of shape (L,)."""
    n, L, _ = lg.shape

    def nll_cols(logT, cols):
        u = lg[:, cols] / np.exp(logT)
        u = u - u.max(-1, keepdims=True)
        ll = u[np.arange(n)[:, None], np.arange(len(cols))[None, :], y[:, None]] - np.log(np.exp(u).sum(-1))
        return -ll.mean()

    if shared:
        t = np.exp(minimize_scalar(lambda a: nll_cols(a, list(range(L))), bounds=(-3, 4), method="bounded").x)
        return np.full(L, t)
    return np.array([np.exp(minimize_scalar(lambda a, j=j: nll_cols(a, [j]), bounds=(-3, 4), method="bounded").x) for j in range(L)])


def evaluate(lg, y, dev, cal, te):
    """Return dict arm -> (size, joint_cov) for B4, BS, B9."""
    out = {}
    P1 = softmax(lg)
    s1 = 1 - P1[np.arange(len(y)), :, y]
    lab = np.concatenate([dev, cal])
    q = np.minimum(J.max_score(s1[lab], ALPHA), 1.0)
    out["B4"] = (mean_total_size(P1[te], q), J.simultaneous_cov(s1[te], q))
    for arm, shared in (("BS", True), ("B9", False)):
        T = fit_T(lg[dev], y[dev], shared)
        P = softmax(lg / T[None, :, None])
        s = 1 - P[np.arange(len(y)), :, y]
        q = np.minimum(J.max_score(s[cal], ALPHA), 1.0)
        out[arm] = (mean_total_size(P[te], q), J.simultaneous_cov(s[te], q))
    return out


def one_item_per_group(pid, seed):
    rng = np.random.default_rng(seed)
    return np.array([rng.choice(np.where(pid == g)[0]) for g in np.unique(pid)])


def roles(n_items, seed):
    perm = np.random.default_rng(seed).permutation(n_items)
    return perm[:NDEV], perm[NDEV:NDEV + NCAL], perm[NDEV + NCAL:]


def run_cell(bench, model, tag, split):
    z = np.load(ROOT / "artifacts/logits" / f"{tag}.npz")
    pid = np.array(json.loads((ROOT / "data/splits" / split).read_text())["pass_id"])
    lg_all, y_all = z["logits"].astype(np.float64), z["y"]
    items = one_item_per_group(pid, SEED)
    lg, y = lg_all[items], y_all[items]
    dev, cal, te = roles(len(items), SEED)
    base = evaluate(lg, y, dev, cal, te)
    rng = np.random.default_rng(SEED + 1)
    boots = {a: [] for a in ("B4", "BS", "B9")}
    for _ in range(B):
        d, c, t = rng.choice(dev, len(dev)), rng.choice(cal, len(cal)), rng.choice(te, len(te))
        r = evaluate(lg, y, d, c, t)
        for a in boots:
            boots[a].append(r[a])
    b = {a: np.array(v) for a, v in boots.items()}  # (B,2): size, cov
    d94 = (b["B9"][:, 0] - b["B4"][:, 0]) / b["B4"][:, 0] * 100
    d9s = (b["B9"][:, 0] - b["BS"][:, 0]) / b["BS"][:, 0] * 100
    dss4 = (b["BS"][:, 0] - b["B4"][:, 0]) / b["B4"][:, 0] * 100
    sens = []
    for k in range(1, 20):
        dv, cl, tt = roles(len(items), SEED + 100 + k)
        r = evaluate(lg, y, dv, cl, tt)
        sens.append(((r["B9"][0] / r["B4"][0] - 1) * 100, (r["BS"][0] / r["B4"][0] - 1) * 100, (r["B9"][0] / r["BS"][0] - 1) * 100))
    sens = np.array(sens)
    return dict(bench=bench, model=model, n_items=len(items), n_test=len(te),
                size_B4=base["B4"][0], size_BS=base["BS"][0], size_B9=base["B9"][0],
                cov_B4=base["B4"][1], cov_BS=base["BS"][1], cov_B9=base["B9"][1],
                B9_vs_B4=(base["B9"][0] / base["B4"][0] - 1) * 100, B9_vs_B4_lo=np.percentile(d94, 2.5), B9_vs_B4_hi=np.percentile(d94, 97.5), p_B9_vs_B4=float((d94 >= 0).mean()),
                B9_vs_BS=(base["B9"][0] / base["BS"][0] - 1) * 100, B9_vs_BS_lo=np.percentile(d9s, 2.5), B9_vs_BS_hi=np.percentile(d9s, 97.5), p_B9_vs_BS=float((d9s >= 0).mean()),
                BS_vs_B4=(base["BS"][0] / base["B4"][0] - 1) * 100, BS_vs_B4_lo=np.percentile(dss4, 2.5), BS_vs_B4_hi=np.percentile(dss4, 97.5),
                sens_B9_vs_B4_med=np.median(sens[:, 0]), sens_BS_vs_B4_med=np.median(sens[:, 1]), sens_B9_vs_BS_med=np.median(sens[:, 2]))


def holm(ps, alpha=0.05):
    order = np.argsort(ps)
    rej = np.zeros(len(ps), bool)
    for rank, i in enumerate(order):
        if ps[i] <= alpha / (len(ps) - rank):
            rej[i] = True
        else:
            break
    return rej


if __name__ == "__main__":
    rows = []
    for bench, model, tag, split in CELLS:
        if not (ROOT / "artifacts/logits" / f"{tag}.npz").exists():
            continue
        r = run_cell(bench, model, tag, split)
        rows.append(r)
        print(bench, model, {k: round(v, 3) for k, v in r.items() if isinstance(v, float)}, flush=True)
    df = pd.DataFrame(rows)
    bel = df[df.bench == "Belebele"].index
    ps = np.concatenate([df.loc[bel, "p_B9_vs_B4"].values, df.loc[bel, "p_B9_vs_BS"].values])
    rej = holm(ps)
    n = len(bel)
    df.loc[bel, "holm_B9_vs_B4"], df.loc[bel, "holm_B9_vs_BS"] = rej[:n], rej[n:]
    df["success_cell"] = (df.B9_vs_B4 < -3) & (df.B9_vs_BS < 0) & df.holm_B9_vs_B4.fillna(False).astype(bool) & df.holm_B9_vs_BS.fillna(False).astype(bool)
    print("Belebele models meeting criterion:", int(df.loc[bel, "success_cell"].sum()), "of", n, "(need >= 2)")
    df.round(4).to_csv(ROOT / "artifacts/tables/a5_ablation.csv", index=False)
