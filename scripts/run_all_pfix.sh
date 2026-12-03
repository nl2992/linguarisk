#!/bin/bash
# Re-run EB-v2 for every cached logit set after the passage-level dev/calibration split fix (2026-12-03). Tags get suffix _pfix.
cd "$(dirname "$0")/.."
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=.venv/Scripts/python.exe
run() { $PY -I scripts/run_eb_v2.py --logits artifacts/logits/$1.npz --tag $2_pfix --workers 8 ${3:+--splits $3} > artifacts/eb_v2_$2_pfix_stdout.txt 2>&1; echo done $2; }
run Qwen2.5-3B-Instruct qwen3b
run Qwen2.5-1.5B-Instruct qwen1p5b
run Qwen3-1.7B qwen3_1p7b
run SmolLM3-3B smollm3
run xnli_Qwen2.5-3B-Instruct xnli_qwen3b xnli_v1.json
run xnli_Qwen2.5-1.5B-Instruct xnli_qwen1p5b xnli_v1.json
run xnli_Qwen3-1.7B xnli_qwen3_1p7b xnli_v1.json
run xnli_SmolLM3-3B xnli_smollm3 xnli_v1.json
run xnli2_Qwen2.5-3B-Instruct xnli2_qwen3b xnli_v2.json
run xnli2_Qwen2.5-1.5B-Instruct xnli2_qwen1p5b xnli_v2.json
run xnli2_Qwen3-1.7B xnli2_qwen3_1p7b xnli_v2.json
for n in Qwen2.5-3B-Instruct Qwen2.5-1.5B-Instruct Qwen3-1.7B SmolLM3-3B xnli_Qwen2.5-3B-Instruct xnli_Qwen2.5-1.5B-Instruct xnli_Qwen3-1.7B xnli_SmolLM3-3B; do $PY -I scripts/run_perlang_real.py $n > /dev/null; done
echo ALLDONE
