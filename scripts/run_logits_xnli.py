"""XNLI cached option-logit pass (K=3: A entailment, B neutral, C contradiction), single forward pass, no generation.
Subset and grouping from data/splits/xnli_v1.json. Output artifacts/logits/xnli_<model>.npz with logits[900, 8, 3]."""
import argparse, json, pathlib, sys, time
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ["en", "zh", "es", "fr", "ar", "hi", "sw", "th"]
ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
ap.add_argument("--max-calls", type=int, required=True)
ap.add_argument("--nf4", action="store_true", help="load weights in 4-bit NF4")
ap.add_argument("--limit", type=int, default=None)
ap.add_argument("--splits", default="xnli_v1.json")
a = ap.parse_args()
sp = json.loads((ROOT / "data/splits" / a.splits).read_text())
rows = sp["rows_idx"]
df = {l: pd.read_parquet(ROOT / f"data/raw/xnli/{l}.parquet").iloc[rows].reset_index(drop=True) for l in LANGS}
N = len(rows) if a.limit is None else a.limit
if N * len(LANGS) > a.max_calls:
    sys.exit(f"ABORT: {N * len(LANGS)} calls exceeds --max-calls {a.max_calls}")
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
for c in "ABC":
    ids = tok.encode(c, add_special_tokens=False)
    assert len(ids) == 1, (c, ids)
    letter_ids.append(ids[0])


def prompt(r):
    nl = chr(10)
    body = nl.join([f"Premise: {r['premise']}", f"Hypothesis: {r['hypothesis']}", "",
                    "What is the relationship between the premise and the hypothesis?",
                    "A. Entailment (the hypothesis must be true)", "B. Neutral (it may or may not be true)",
                    "C. Contradiction (the hypothesis must be false)", "",
                    "Answer with a single letter (A, B or C)."])
    try:
        t = tok.apply_chat_template([{"role": "user", "content": body}], tokenize=False, add_generation_prompt=True, enable_thinking=False)
    except TypeError:
        t = tok.apply_chat_template([{"role": "user", "content": body}], tokenize=False, add_generation_prompt=True)
    return t + "Answer: "


out = np.full((N, len(LANGS), 3), np.nan, dtype=np.float32)
n_calls, t0 = 0, time.time()
with torch.no_grad():
    for i in range(N):
        for j, l in enumerate(LANGS):
            if n_calls >= a.max_calls:
                sys.exit("ABORT: call cap hit")
            enc = tok(prompt(df[l].iloc[i]), return_tensors="pt", truncation=True, max_length=3000).to("cuda")
            out[i, j] = model(**enc).logits[0, -1].float()[letter_ids].cpu().numpy()
            n_calls += 1
        if i % 100 == 0:
            print(i, n_calls, f"{time.time() - t0:.0f}s", flush=True)
assert not np.isnan(out).any()
y = df["en"].label.values[:N].astype(int)
tag = {"xnli_v2.json": "xnli2_", "xnli_v3.json": "xnli3_"}.get(a.splits, "xnli_") + a.model.split("/")[-1] + ("" if a.limit is None else f"_limit{a.limit}")
(ROOT / "artifacts/logits").mkdir(parents=True, exist_ok=True)
np.savez(ROOT / f"artifacts/logits/{tag}.npz", logits=out, y=y, langs=np.array(LANGS))
print("calls", n_calls, "acc by lang", dict(zip(LANGS, (out.argmax(-1) == y[:, None]).mean(0).round(3))))
