"""Cached option-logit pass on Belebele (single forward pass per item x language, no generation).
Usage: <python with torch+transformers> scripts/run_logits.py --model Qwen/Qwen2.5-3B-Instruct --max-calls 7200 [--limit N]
Writes artifacts/logits/<model_tag>.npz with logits[N_rows, L, 4] aligned to data/splits/belebele_v1.json row order
(English row order; languages joined by (link, question_number)). Aborts loudly if calls would exceed --max-calls.
"""
import argparse
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/belebele"
LANGS = ["eng_Latn", "zho_Hans", "spa_Latn", "fra_Latn", "arb_Arab", "hin_Deva", "swh_Latn", "tha_Thai"]

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
ap.add_argument("--max-calls", type=int, required=True)
ap.add_argument("--nf4", action="store_true", help="load weights in 4-bit NF4")
ap.add_argument("--limit", type=int, default=None)
a = ap.parse_args()

load = lambda l: [json.loads(x) for x in (RAW / f"{l}.jsonl").read_text(encoding="utf-8").splitlines()]
base = load("eng_Latn")
key = lambda r: (r["link"], r["question_number"])
data = {}
for l in LANGS:
    m = {key(r): r for r in load(l)}
    data[l] = [m[key(r)] for r in base]
N = len(base) if a.limit is None else a.limit
calls = N * len(LANGS)
if calls > a.max_calls:
    sys.exit(f"ABORT: {calls} calls exceeds --max-calls {a.max_calls}")

import torch  # noqa: E402
from transformers import AutoModelForCausalLM, AutoTokenizer  # noqa: E402

tok = AutoTokenizer.from_pretrained(a.model)
if a.nf4:  # 4-bit NF4 weights, bf16 compute (needed for models that do not fit in bf16 on an 8 GB card); disclosed per model
    from transformers import BitsAndBytesConfig
    qc = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.bfloat16)
    model = AutoModelForCausalLM.from_pretrained(a.model, quantization_config=qc, device_map="cuda").eval()
else:
    model = AutoModelForCausalLM.from_pretrained(a.model, dtype=torch.bfloat16, device_map="cuda").eval()
letter_ids = []
for c in "ABCD":
    ids = tok.encode(c, add_special_tokens=False)
    assert len(ids) == 1, (c, ids)
    letter_ids.append(ids[0])


def prompt(r):
    body = (f"Passage:\n{r['flores_passage']}\n\nQuestion: {r['question']}\n"
            f"A. {r['mc_answer1']}\nB. {r['mc_answer2']}\nC. {r['mc_answer3']}\nD. {r['mc_answer4']}\n\n"
            "Answer with a single letter (A, B, C or D).")
    msgs = [{"role": "user", "content": body}]
    return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False) + "Answer: "


out = np.full((N, len(LANGS), 4), np.nan, dtype=np.float32)
n_calls = 0
t0 = time.time()
with torch.no_grad():
    for i in range(N):
        for j, l in enumerate(LANGS):
            if n_calls >= a.max_calls:
                sys.exit("ABORT: call cap hit")
            enc = tok(prompt(data[l][i]), return_tensors="pt", truncation=True, max_length=3000).to("cuda")
            lg = model(**enc).logits[0, -1].float()
            out[i, j] = lg[letter_ids].cpu().numpy()
            n_calls += 1
        if i % 50 == 0:
            print(i, n_calls, f"{time.time() - t0:.0f}s", flush=True)
assert not np.isnan(out).any(), "NaN logits"
tag = a.model.split("/")[-1] + ("" if a.limit is None else f"_limit{a.limit}")
d = ROOT / "artifacts/logits"
d.mkdir(parents=True, exist_ok=True)
y = np.array([int(r["correct_answer_num"]) - 1 for r in base[:N]])
np.savez(d / f"{tag}.npz", logits=out, y=y, langs=np.array(LANGS))
acc = (out.argmax(-1) == y[:, None]).mean(0)
print("calls", n_calls, "acc by lang", dict(zip(LANGS, acc.round(3))))
