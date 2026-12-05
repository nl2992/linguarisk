"""Third task (Addendum A17): Global-MMLU-Lite, 8 languages, aligned by sample_id. Downloads parquet files (about 0.5 MB per language),
writes data/raw/gmmlu/<lang>_<split>.parquet and data/splits/gmmlu_v1.json (frozen item order and roles). No model calls.
Usage: python scripts/prepare_gmmlu.py"""
import hashlib
import json
import pathlib

import numpy as np
import pandas as pd
from huggingface_hub import hf_hub_download

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ["en", "fr", "hi", "sw", "es", "zh", "ar", "id"]
RAW = ROOT / "data/raw/gmmlu"
RAW.mkdir(parents=True, exist_ok=True)
frames = {}
for l in LANGS:
    parts = []
    for sp in ("test", "dev"):
        p = hf_hub_download("CohereLabs/Global-MMLU-Lite", f"{l}/{sp}-00000-of-00001.parquet", repo_type="dataset")
        d = pd.read_parquet(p)
        d["split"] = sp
        parts.append(d)
    frames[l] = pd.concat(parts, ignore_index=True).set_index("sample_id")
ids = sorted(set.intersection(*[set(f.index) for f in frames.values()]))
print("aligned ids", len(ids), "per-language sizes", {l: len(f) for l, f in frames.items()})
agree = np.ones(len(ids), bool)  # rule (A17): drop items whose gold letter differs in any language (translation artefacts)
for l in LANGS:
    agree &= frames[l].loc[ids].answer.values == frames["en"].loc[ids].answer.values
print("dropped for answer disagreement:", int((~agree).sum()))
ids = [i for i, k in zip(ids, agree) if k]
for l in LANGS:
    frames[l].loc[ids].reset_index().to_parquet(RAW / f"{l}_all.parquet")
rng = np.random.default_rng(20261207)
perm = rng.permutation(len(ids)).tolist()
roles = dict(dev=perm[:150], cal=perm[150:300], test=perm[300:])
sp = {"dataset": "CohereLabs/Global-MMLU-Lite", "langs": LANGS, "sample_ids": ids, "seed": 20261207, "roles": roles,
      "sha256": hashlib.sha256(json.dumps([ids, roles]).encode()).hexdigest()}
(ROOT / "data/splits/gmmlu_v1.json").write_text(json.dumps(sp))
print("roles", {k: len(v) for k, v in roles.items()}, sp["sha256"][:12])
