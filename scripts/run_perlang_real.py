"""Joint coverage of per-language (marginal) calibration vs joint methods on real logits, by L (nested prefixes of a fixed language order). CPU only."""
import json, pathlib, sys
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from linguarisk.methods import joint as J
z = np.load(ROOT / "artifacts/logits" / ((sys.argv[1] if len(sys.argv) > 1 else "Qwen2.5-3B-Instruct") + ".npz"))
langs = list(z["langs"]); lg = z["logits"].astype(float); y = z["y"]
XN = len(sys.argv) > 1 and sys.argv[1].startswith("xnli")
pid = np.array(json.loads((ROOT / "data/splits" / ("xnli_v1.json" if XN else "belebele_v1.json")).read_text())["pass_id"])
p = np.exp(lg - lg.max(-1, keepdims=True)); p /= p.sum(-1, keepdims=True)
s_all = 1 - p[np.arange(len(y)), :, y]
order = ["en", "fr", "hi", "sw", "es", "zh", "ar", "th"] if XN else ["eng_Latn", "fra_Latn", "hin_Deva", "swh_Latn", "spa_Latn", "zho_Hans", "arb_Arab", "tha_Thai"]
alpha, N = 0.10, 400
res = {}
for L in [1, 2, 4, 6, 8]:
    idx = [langs.index(l) for l in order[:L]]
    s = s_all[:, idx]; out = []
    for rep in range(200):
        ups = np.random.default_rng(rep).permutation(np.unique(pid)); nt = int(round(0.3 * len(ups)))
        te = np.where(np.isin(pid, ups[-nt:]))[0]; lab = []
        for q in ups[:-nt]:
            lab += np.where(pid == q)[0].tolist()
            if len(lab) >= N: break
        lab = np.array(lab[:N])
        qpl = J.per_language(s[lab], alpha); qmx = J.max_score(s[lab], alpha)
        out.append((J.simultaneous_cov(s[te], np.minimum(qpl, 1)), J.simultaneous_cov(s[te], np.minimum(qmx, 1))))
    out = np.array(out).mean(0); res[L] = out; (ROOT / "artifacts/tables").mkdir(exist_ok=True)
    print(f"L={L}: per-language joint cov {out[0]:.3f}, max-score joint cov {out[1]:.3f}")

import pandas as pd
name = sys.argv[1] if len(sys.argv) > 1 else "Qwen2.5-3B-Instruct"
pd.DataFrame([dict(model=name, L=L, per_language_joint_cov=v[0], maxscore_joint_cov=v[1]) for L, v in res.items()]).round(4).to_csv(ROOT / f"artifacts/tables/perlang_coverage_{name}.csv", index=False)
