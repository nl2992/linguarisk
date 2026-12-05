# LLM call ledger (local open-weight only; no paid APIs)
| date | model | purpose | cap (--max-calls) | actual | notes |
|---|---|---|---|---|---|
| 2026-12-02 | Qwen/Qwen2.5-3B-Instruct (bf16, local cache) | smoke: 20 items x 8 langs | 160 | 160 | check prompt, letter tokens, memory |
| 2026-12-02 | Qwen/Qwen2.5-3B-Instruct | full Belebele option logits, 900 x 8 | 7200 | 7200 (completed run, 6240 s). An earlier nohup launch was still alive, competed for the GPU and died with CUDA OOM; its partial calls produced no output and are not counted but did cost compute |  single forward pass per call, no generation. Chosen over Phi-4-mini (7.6 GB bf16) because 8 GB VRAM leaves no activation headroom; deviation from PLAN recorded |
| 2026-12-02 | Qwen/Qwen2.5-3B-Instruct | smoke rerun (first run crashed at save: answer label was a string; 160 calls spent, no output) | 160 | total smoke spend 320 |
| 2026-12-02 | Qwen/Qwen2.5-1.5B-Instruct | second model (regime boundary), 900 x 8 | 7200 | 7200 (540 s) | narrower or different skill spread expected; same prompt and script |
| 2026-12-02 | tiiuae/Falcon3-3B-Instruct | third model attempt | 160 | 0 (aborted: local cache incomplete, download failed) | same prompt/script; if letter tokens are not single tokens the script asserts and spends 0 calls |
| 2026-12-02 | ibm-granite/granite-3.3-2b-instruct | third model attempt | 160 | 0 (aborted: not fully cached, offline) | |
| 2026-12-02 | Qwen/Qwen3-1.7B (same developer, newer generation; thinking off) | third model: smoke 20x8 then full 900x8, HF offline | 160 + 7200 | 160 + 7200 done | Falcon3 and Granite caches incomplete; Phi-4-mini too large for 8 GB |
| 2026-12-02 | Qwen/Qwen2.5-3B-Instruct | XNLI smoke 20x8 | 160 | 160 | prompt/letter check |
| 2026-12-02 | Qwen/Qwen2.5-3B-Instruct | XNLI 900 x 8 (protocol EB-v3, hash 854c650839b972c0) | 7200 | 7200 | |
| 2026-12-02 | Qwen/Qwen2.5-1.5B-Instruct | XNLI 900 x 8 | 7200 | 7200 | |
| 2026-12-02 | Qwen/Qwen3-1.7B | XNLI 900 x 8 | 7200 | 7200 | |
| 2026-12-02 | Qwen/Qwen2.5-3B-Instruct | XNLI fresh subset v2 (A3 confirmation) 900 x 8 | 7200 | 7200 | protocol hash 004165b42a70fa16 |
| 2026-12-02 | Qwen/Qwen2.5-1.5B-Instruct | XNLI fresh subset v2 900 x 8 | 7200 | 7200 | |
| 2026-12-02 | Qwen/Qwen3-1.7B | XNLI fresh subset v2 900 x 8 | 7200 | 7200 | |
| 2026-12-03 | HuggingFaceTB/SmolLM3-3B (non-Qwen, Apache-2.0, rev a07cc9a0) | smoke 20x8 Belebele (loaded from local snapshot path) | 160 | 160 | |
| 2026-12-03 | HuggingFaceTB/SmolLM3-3B | Belebele 900 x 8 (A4) | 7200 | 7200 | |
| 2026-12-03 | HuggingFaceTB/SmolLM3-3B | XNLI v1 900 x 8 (A4) | 7200 | 7200 | |
| 2026-12-04 | Qwen/Qwen3-1.7B | XNLI v3 800 x 8 (A6, one hypothesis per premise) | 6400 | 6400 | |
| 2026-12-04 | HuggingFaceTB/SmolLM3-3B | XNLI v3 800 x 8 (A6) | 6400 | 6400 | relaunched 2026-12-04 after GPU-contention abort |
| 2026-12-03 | ibm-granite/granite-3.3-2b-instruct | Belebele 900 x 8 (A11) | 7200 | 7200 | |
| 2026-12-03 | ibm-granite/granite-3.3-2b-instruct | XNLI v3 800 x 8 (A11) | 6400 | 6400 | |
| 2026-12-04 | microsoft/Phi-4-mini-instruct (NF4) | Belebele 900 x 8 (A13) | 7200 | 7200 | 4-bit NF4 weights |
| 2026-12-04 | microsoft/Phi-4-mini-instruct (NF4) | XNLI v3 800 x 8 (A13) | 6400 | 6400 | 4-bit NF4 weights |
| 2026-12-04 | tiiuae/Falcon3-3B-Instruct (NF4) | Belebele 900 x 8 (A13) | 7200 | 7200 | 4-bit NF4 weights |
| 2026-12-04 | tiiuae/Falcon3-3B-Instruct (NF4) | XNLI v3 800 x 8 (A13) | 6400 | 6400 | 4-bit NF4 weights |
| 2026-12-04 | meta-llama/Llama-3.1-8B-Instruct (unsloth bnb-4bit, NF4) | Belebele 900 x 8 (A13) | 7200 | 7200 | pre-quantised 4-bit weights; held out of A9/A12 fitting
| 2026-12-04 | meta-llama/Llama-3.1-8B-Instruct (unsloth bnb-4bit, NF4) | XNLI v3 800 x 8 (A13) | 6400 | 6400 | pre-quantised 4-bit weights
| 2026-12-04 | Qwen/Qwen2.5-1.5B-Instruct | Global-MMLU-Lite plumbing check, 8 items x 8 languages (A17), discarded | 64 | 64 | smoke test only
