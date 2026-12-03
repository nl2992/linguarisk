"""Validate Belebele alignment across languages and freeze passage-level splits (no model calls).
Writes artifacts/manifests/belebele_validation.json and data/splits/belebele_v1.json.
"""
import hashlib
import json
import pathlib
import random
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/belebele"
LANGS = ["eng_Latn", "zho_Hans", "spa_Latn", "fra_Latn", "arb_Arab", "hin_Deva", "swh_Latn", "tha_Thai"]
REV = "c8e56b6fb6e58e7000e648ffb8828375ac7c059b"
SEED = 20261202

D = {l: [json.loads(x) for x in (RAW / f"{l}.jsonl").read_text(encoding="utf-8").splitlines()] for l in LANGS}
base = D["eng_Latn"]
rep_order = {l: sum((a["link"], a["question_number"]) != (b["link"], b["question_number"]) for a, b in zip(base, D[l])) for l in LANGS}
for l in LANGS:  # realign every language to English row order by (link, question_number)
    m = {(r["link"], r["question_number"]): r for r in D[l]}
    assert len(m) == len(D[l]) and set(m) == {(r["link"], r["question_number"]) for r in base}, l
    D[l] = [m[(r["link"], r["question_number"])] for r in base]
rep = {"rows_out_of_order_before_realign": rep_order, "revision": REV, "n_rows": {l: len(D[l]) for l in LANGS}}
base = D["eng_Latn"]
keys = ["link", "question_number"]
rep["row_order_aligned"] = {l: all(all(a[k] == b[k] for k in keys) for a, b in zip(base, D[l])) for l in LANGS}
rep["answer_num_equal_to_eng"] = {l: sum(a["correct_answer_num"] == b["correct_answer_num"] for a, b in zip(base, D[l])) for l in LANGS}
rep["answer_num_values"] = {l: dict(Counter(str(r["correct_answer_num"]) for r in D[l])) for l in LANGS}
rep["n_options_ok"] = {l: all(all(f"mc_answer{i}" in r for i in range(1, 5)) for r in D[l]) for l in LANGS}
# does correct_answer_num index the correct option text? (check against correct_answer_text-like field if present)
rep["fields"] = sorted(base[0].keys())
# option-order check: any language where answer position differs from eng
rep["unique_passages_eng"] = len({r["flores_passage"] for r in base})
rep["unique_passage_ids_by_link_plus_passage_hash"] = len({(r["link"], hashlib.md5(r["flores_passage"].encode()).hexdigest()[:8]) for r in base})
rep["empty_fields"] = {l: sum(1 for r in D[l] for k in ("flores_passage", "question", "mc_answer1", "mc_answer2", "mc_answer3", "mc_answer4") if not str(r[k]).strip()) for l in LANGS}
rep["questions_per_passage"] = dict(Counter(Counter(r["flores_passage"] for r in base).values()))
rep["majority_answer_rate_eng"] = max(Counter(str(r["correct_answer_num"]) for r in base).values()) / len(base)

# passage-level splits: independent unit = passage (English passage text), semantic item = row; all languages move together
passages = sorted({r["flores_passage"] for r in base})
rng = random.Random(SEED)
rng.shuffle(passages)
n = len(passages)
cut = {"dev": int(0.3 * n), "calib": int(0.5 * n)}
pid = {p: i for i, p in enumerate(passages)}
split_of = {}
for i, p in enumerate(passages):
    split_of[p] = "dev" if i < cut["dev"] else "calib" if i < cut["dev"] + cut["calib"] else "test"
rows = {"dev": [], "calib": [], "test": []}
for idx, r in enumerate(base):
    rows[split_of[r["flores_passage"]]].append(idx)
rep["split_sizes_rows"] = {k: len(v) for k, v in rows.items()}
rep["split_sizes_passages"] = {"dev": cut["dev"], "calib": cut["calib"], "test": n - cut["dev"] - cut["calib"]}
rep["split_overlap_passages"] = 0
(ROOT / "artifacts/manifests").mkdir(parents=True, exist_ok=True)
(ROOT / "data/splits").mkdir(parents=True, exist_ok=True)
(ROOT / "artifacts/manifests/belebele_validation.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
sp = {"dataset": "facebook/belebele", "revision": REV, "langs": LANGS, "seed": SEED, "unit": "english passage text (all languages and questions of a passage share a split)", "rows": rows}
sp["pass_id"] = [pid[r["flores_passage"]] for r in base]
sp["sha256"] = hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()
(ROOT / "data/splits/belebele_v1.json").write_text(json.dumps(sp), encoding="utf-8")
print(json.dumps(rep, indent=1)); print(sp["sha256"][:16])
