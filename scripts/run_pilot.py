"""CPU smoke on SYNTHETIC aligned scores: marginal-vs-joint coverage and total set size (E1/E4 shape check)."""
import csv, pathlib, sys
import numpy as np, pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT/"src"))
from linguarisk.methods import joint as J
from linguarisk.data.synthetic import generate, scores, mean_total_size

SK = [2.0, 1.8, 1.6, 1.5, 1.0, 0.8, 0.4, 0.2]    # 8 'languages', high -> low resource
def run(alpha=0.10, L=8, rho=0.6, reps=100, n=200):
    rows = []
    for r in range(reps):
        p, y = generate(3 * n + 2000, SK[:L], rho, seed=r)
        dev, cal, te = np.split(np.arange(len(y)), [n, 2 * n]); te = np.arange(2 * n, len(y))
        sd, sc, st = scores(p[dev], y[dev]), scores(p[cal], y[cal]), scores(p[te], y[te])
        size_dev = lambda q: mean_total_size(p[dev], q)
        w = J.optimise_scales_sizefn(sd, size_dev, alpha)
        for name, q in [("B1_pooled", J.pooled(sc, alpha)), ("B2_per_language", J.per_language(sc, alpha)),
                        ("B3_bonferroni", J.bonferroni(sc, alpha)), ("B4_max_score", J.max_score(sc, alpha)),
                        ("B6_dev_normalised", J.dev_normalised(sd, sc, alpha)), ("M2_dev_optimised_scales", J.max_score(sc, alpha, w))]:
            q = np.minimum(q, 1.0)
            rows.append([name, L, rho, alpha, r, J.simultaneous_cov(st, q), J.lang_cov(st, q).min(), mean_total_size(p[te], q)])
    return rows
if __name__ == "__main__":
    out = [x for L in (2, 4, 8) for x in run(L=L)]
    d = pd.DataFrame(out, columns=["method","L","rho","alpha","rep","joint_cov","worst_lang_cov","total_size"])
    (ROOT/"artifacts/tables").mkdir(parents=True, exist_ok=True); d.to_csv(ROOT/"artifacts/tables/pilot_smoke_synthetic.csv", index=False)
    print(d.groupby(["L","method"])[["joint_cov","worst_lang_cov","total_size"]].mean().round(3).to_string())
