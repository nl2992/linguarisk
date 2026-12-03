"""Addendum A3 confirmation criterion (docs/protocol_equalbudget_v3.md). Paired bootstrap over replicates, L=8, N=400, alpha=0.10.
(i) B9 < B4 with CI upper bound < 0 in >= 2 of 3 models; (ii) no model with B9 > M2 by >= 3% with CI lower bound > 0."""
import pathlib, numpy as np, pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[1]
rng = np.random.default_rng(7)
def rel(sz, a, b, B=10000):
    d = ((sz[a] - sz[b]) / sz[b]).to_numpy(); bs = d[rng.integers(0, len(d), (B, len(d)))].mean(1)
    return d.mean(), *np.percentile(bs, [2.5, 97.5])
res = []
for tag in ["xnli2_qwen3b_pfix", "xnli2_qwen1p5b_pfix", "xnli2_qwen3_1p7b_pfix"]:
    f = ROOT / f"artifacts/tables/eb_v2_raw_{tag}.csv"
    if not f.exists(): continue
    df = pd.read_csv(f); g = df[(df.nlang == 8) & (df.N == 400) & (df.alpha == 0.10)]
    sz = g.pivot(index="rep", columns="method", values="size"); cov = g.groupby("method").joint_cov.mean()
    r1, r2 = rel(sz, "B9", "B4"), rel(sz, "B9", "M2")
    res.append(dict(model=tag, B9_vs_B4=r1[0], lo1=r1[1], hi1=r1[2], B9_vs_M2=r2[0], lo2=r2[1], hi2=r2[2], B9_cov=cov["B9"]))
t = pd.DataFrame(res); print(t.round(3).to_string(index=False))
if len(t) == 3:
    c1 = (t.hi1 < 0).sum() >= 2; c2 = not ((t.B9_vs_M2 >= 0.03) & (t.lo2 > 0)).any()
    print(f"criterion (i) B9<B4 in >=2/3 models with CI<0: {c1}; (ii) B9 never worse than M2 by margin: {c2}; CONFIRMED={c1 and c2}")
else:
    print(f"only {len(t)}/3 models available")
t.to_csv(ROOT / "artifacts/tables/a3_confirmation.csv", index=False)
