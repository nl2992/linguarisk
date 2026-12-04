"""Addendum A10: probability score vs APS score, with and without temperatures. Belebele independent units. CPU only."""
import json
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from linguarisk.methods import joint as J  # noqa: E402
from run_a5_ablation import CELLS, fit_T, one_item_per_group, roles, softmax  # noqa: E402

ALPHA, B = 0.10, 500


def aps(P):
    """Non-randomised APS score for every option: mass of options with probability >= its own. (n,L,K)."""
    return ((P[..., None, :] >= P[..., :, None]) * P[..., None, :]).sum(-1)


def run(lg, y, dev, cal, te):
    out, Ts_all = {}, {}
    lab = np.concatenate([dev, cal])
    for name, shared, use_T, score in (("B4-prob", None, False, "prob"), ("B4-APS", None, False, "aps"), ("BS-prob", True, True, "prob"), ("B9-prob", False, True, "prob"),
                                       ("BS-APS", True, True, "aps"), ("B9-APS", False, True, "aps")):
        if use_T:
            T = fit_T(lg[dev], y[dev], shared)
            Ts_all[name] = T
            P = softmax(lg / T[None, :, None])
        else:
            P = softmax(lg)
        S = (1 - P) if score == "prob" else aps(P)
        s = S[np.arange(len(y)), :, y]
        q = np.minimum(J.max_score(s[lab] if not use_T else s[cal], ALPHA) if use_T else J.max_score(s[lab], ALPHA), 1.0)
        n = (S[te] <= q[None, :, None]).sum(-1)
        out[name] = dict(size=float(n.sum(1).mean()), cov=J.simultaneous_cov(s[te], q), removed=float((P.shape[-1] - n).mean()))
    return out, Ts_all


rows = []
for bench, model, tag, split in CELLS[:4]:
    z = np.load(ROOT / "artifacts/logits" / f"{tag}.npz")
    pid = np.array(json.loads((ROOT / "data/splits" / split).read_text())["pass_id"])
    items = one_item_per_group(pid, 20261204)
    lg, y = z["logits"].astype(float)[items], z["y"][items]
    dev, cal, te = roles(len(items), 20261204)
    base, Ts = run(lg, y, dev, cal, te)
    rng = np.random.default_rng(5)
    bs = {k: [] for k in base}
    logT = {k: [] for k in Ts}
    for _ in range(B):
        r, t = run(lg, y, rng.choice(dev, len(dev)), rng.choice(cal, len(cal)), rng.choice(te, len(te)))
        for k in r:
            bs[k].append(r[k]["size"])
        for k in t:
            logT[k].append(np.log(t[k]))
    for k, v in base.items():
        d = np.array(bs[k]) / np.array(bs["B4-prob"]) - 1
        rows.append(dict(model=model, arm=k, size=v["size"], cov=v["cov"], removed=v["removed"], vs_B4prob_pct=100 * (v["size"] / base["B4-prob"]["size"] - 1),
                         lo=100 * np.percentile(d, 2.5), hi=100 * np.percentile(d, 97.5),
                         T_cv=float(np.std(Ts[k]) / np.mean(Ts[k])) if k in Ts else np.nan, T_boot_sd_logT=float(np.mean(np.std(np.array(logT[k]), axis=0))) if k in logT else np.nan))
    print(model, flush=True)
o = pd.DataFrame(rows)
o.round(4).to_csv(ROOT / "artifacts/tables/a10_aps.csv", index=False)
print(o.round(2).to_string(index=False))
