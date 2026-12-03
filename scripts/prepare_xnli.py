"""Select a fixed XNLI subset (300 premises x their 3 hypotheses = 900 rows), aligned across 8 languages, grouped by premise.
Writes data/splits/xnli_v1.json (row indices into the English test parquet, pass_id = premise group). No model calls."""
import hashlib, json, pathlib
import numpy as np, pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[1]
L = ["en", "zh", "es", "fr", "ar", "hi", "sw", "th"]
d = {l: pd.read_parquet(ROOT / f"data/raw/xnli/{l}.parquet") for l in L}
en = d["en"]
assert all(len(d[l]) == len(en) and (d[l].label.values == en.label.values).all() for l in L)
prem = en.premise.values
import sys
V2 = len(sys.argv) > 1 and sys.argv[1] == "v2"
V3 = len(sys.argv) > 1 and sys.argv[1] == "v3"
uniq = sorted(set(prem))
if V3:  # Addendum A6: 800 premises not in v1/v2, ONE seeded hypothesis each (label-blind)
    used = set()
    for f in ("xnli_v1.json", "xnli_v2.json"):
        used |= set(prem[json.loads((ROOT / "data/splits" / f).read_text())["rows_idx"]])
    pool = [i for i, u in enumerate(uniq) if u not in used]
    rng3 = np.random.default_rng(20261205)
    chosen = sorted(rng3.choice(pool, 800, replace=False).tolist())
    pid_of = {uniq[i]: k for k, i in enumerate(chosen)}
    by = {}
    for i in range(len(en)):
        if prem[i] in pid_of:
            by.setdefault(prem[i], []).append(i)
    rows = [int(rng3.choice(by[uniq[i]])) for i in chosen]
    pass_id = [pid_of[prem[i]] for i in rows]
    sp = {"dataset": "facebook/xnli", "langs": L, "rows_idx": rows, "pass_id": pass_id, "seed": 20261205,
          "sha256": hashlib.sha256(json.dumps([rows, pass_id]).encode()).hexdigest()}
    (ROOT / "data/splits/xnli_v3.json").write_text(json.dumps(sp), encoding="utf-8")
    print("v3", len(rows), sp["sha256"][:16]); sys.exit(0)
if V2:
    used = set(prem[json.loads((ROOT / "data/splits/xnli_v1.json").read_text())["rows_idx"]])
    pool = [i for i, u in enumerate(uniq) if u not in used]
    chosen = sorted(np.random.default_rng(20261203).choice(pool, 300, replace=False).tolist())
else:
    chosen = sorted(np.random.default_rng(20261202).choice(len(uniq), 300, replace=False).tolist())
pid_of = {uniq[i]: k for k, i in enumerate(chosen)}
rows = [i for i in range(len(en)) if prem[i] in pid_of]
pass_id = [pid_of[prem[i]] for i in rows]
# alignment caveat: premises are only unique in English; rows are matched across languages by row index (labels verified equal)
rep = {"n_rows": len(rows), "n_premises": len(chosen), "label_counts": pd.Series(en.label.values[rows]).value_counts().to_dict(),
       "rows_per_premise": pd.Series(pass_id).value_counts().value_counts().to_dict()}
sp = {"dataset": "facebook/xnli", "revision": "b8dd5d7af51114dbda02c0e3f6133f332186418e", "langs": L, "rows_idx": rows, "pass_id": pass_id, "seed": 20261203 if V2 else 20261202}
sp["sha256"] = hashlib.sha256(json.dumps([rows, pass_id]).encode()).hexdigest()
(ROOT / ("data/splits/xnli_v2.json" if V2 else "data/splits/xnli_v1.json")).write_text(json.dumps(sp), encoding="utf-8")
print(rep, sp["sha256"][:16])
