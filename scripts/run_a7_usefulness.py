"""Addendum A7: usefulness grid on independent units (Belebele one item per passage; XNLI v3). CPU only.
Usage: python scripts/run_a7_usefulness.py"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from linguarisk.methods import joint as J  # noqa: E402
from run_a5_ablation import fit_T, one_item_per_group, roles, softmax  # noqa: E402

ORD_B = ["eng_Latn", "fra_Latn", "hin_Deva", "swh_Latn", "spa_Latn", "zho_Hans", "arb_Arab", "tha_Thai"]
ORD_X = ["en", "fr", "hi", "sw", "es", "zh", "ar", "th"]
LS, ALPHAS, B = (1, 2, 4, 8), (0.05, 0.10, 0.20), 200
ARMS = ("PL", "B3", "B4", "BS", "B9", "BH")


def info(P, s, q, te):
    sets = (1 - P[te]) <= q[None, :, None]
    n = sets.sum(-1)
    K = P.shape[-1]
    return dict(cov=J.simultaneous_cov(s[te], q), removed=float((K - n).mean()), full=float((n == K).mean()), le2=float((n <= 2).all(1).mean()), size=float(n.sum(1).mean()))


def arms(lg, y, dev, cal, te, alpha):
    out = {}
    lab = np.concatenate([dev, cal])
    P1 = softmax(lg)
    s1 = 1 - P1[np.arange(len(y)), :, y]
    out["PL"] = info(P1, s1, np.minimum(J.per_language(s1[lab], alpha), 1.0), te)
    out["B3"] = info(P1, s1, np.minimum(J.bonferroni(s1[lab], alpha), 1.0), te)
    out["B4"] = info(P1, s1, np.minimum(J.max_score(s1[lab], alpha), 1.0), te)
    Ts = fit_T(lg[dev], y[dev], True)
    Tl = fit_T(lg[dev], y[dev], False)
    for name, T in (("BS", Ts), ("B9", Tl), ("BH", np.sqrt(Ts * Tl))):
        P = softmax(lg / T[None, :, None])
        s = 1 - P[np.arange(len(y)), :, y]
        out[name] = info(P, s, np.minimum(J.max_score(s[cal], alpha), 1.0), te)
    return out


NEW_B = (("Granite-3.3-2B", "granite-3.3-2b-instruct"), ("Phi-4-mini (NF4)", "Phi-4-mini-instruct-nf4"), ("Falcon3-3B (NF4)", "Falcon3-3B-Instruct-nf4"), ("Llama-3.1-8B (NF4)", "Llama-3.1-8B-Instruct-nf4"))  # A11 models, held out of A9 fitting


def cells():
    bel = json.loads((ROOT / "data/splits/belebele_v1.json").read_text())["pass_id"]
    for m, tag in (("Qwen2.5-3B", "Qwen2.5-3B-Instruct"), ("Qwen2.5-1.5B", "Qwen2.5-1.5B-Instruct"), ("Qwen3-1.7B", "Qwen3-1.7B"), ("SmolLM3-3B", "SmolLM3-3B"), *NEW_B):
        if not (ROOT / f"artifacts/logits/{tag}.npz").exists():
            continue
        z = np.load(ROOT / f"artifacts/logits/{tag}.npz")
        items = one_item_per_group(np.array(bel), 20261204)
        dev, cal, te = roles(len(items), 20261204)
        yield "Belebele", m, z["logits"].astype(float)[items], z["y"][items], list(z["langs"]), ORD_B, dev, cal, te
    for m in ("Qwen3-1.7B", "SmolLM3-3B", *[x[0] for x in NEW_B]):
        tag = dict(NEW_B).get(m, m)
        if not (ROOT / f"artifacts/logits/xnli3_{tag}.npz").exists():
            continue
        z = np.load(ROOT / f"artifacts/logits/xnli3_{tag}.npz")
        perm = np.random.default_rng(20261205).permutation(len(z["y"]))
        yield "XNLI v3", m, z["logits"].astype(float), z["y"], list(z["langs"]), ORD_X, perm[:200], perm[200:400], perm[400:]


if __name__ == "__main__":
    rows, ci = [], []
    for bench, m, lg_all, y, langs, order, dev, cal, te in cells():
        for L in LS:
            lg = lg_all[:, [langs.index(l) for l in order[:L]]]
            for a in ALPHAS:
                for arm, r in arms(lg, y, dev, cal, te, a).items():
                    rows.append(dict(bench=bench, model=m, L=L, alpha=a, arm=arm, **r))
        lg = lg_all[:, [langs.index(l) for l in order]]
        rng = np.random.default_rng(7)
        bs = {a: [] for a in ARMS}
        for _ in range(B):
            r = arms(lg, y, rng.choice(dev, len(dev)), rng.choice(cal, len(cal)), rng.choice(te, len(te)), 0.10)
            for a in ARMS:
                bs[a].append([r[a]["cov"], r[a]["size"], r[a]["removed"], r[a]["full"], r[a]["le2"]])
        for a in ARMS:
            v = np.array(bs[a])
            ci.append(dict(bench=bench, model=m, arm=a, **{f"{k}_{p}": np.percentile(v[:, i], q) for i, k in enumerate(["cov", "size", "removed", "full", "le2"]) for p, q in (("lo", 2.5), ("hi", 97.5))}))
        print(bench, m, "done", flush=True)
    pd.DataFrame(rows).round(4).to_csv(ROOT / "artifacts/tables/a7_grid.csv", index=False)
    pd.DataFrame(ci).round(4).to_csv(ROOT / "artifacts/tables/a7_ci_L8_a10.csv", index=False)
