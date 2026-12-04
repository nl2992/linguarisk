#!/bin/bash
# A13 scoring chain: usage chain_a13.sh <snapshot_dir> <output_name> ; NF4. Belebele then XNLI v3. Stops on first failure.
set -e
cd /c/Users/nigel/Desktop/ACL-27/linguarisk
S="$1"; N="$2"; H=$(basename "$S")
.venv/Scripts/python.exe scripts/run_logits.py --model "$S" --max-calls 7200 --nf4 > artifacts/run_${N}_bel.log 2>&1
mv artifacts/logits/$H.npz artifacts/logits/$N.npz
.venv/Scripts/python.exe scripts/run_logits_xnli.py --model "$S" --max-calls 6400 --splits xnli_v3.json --nf4 > artifacts/run_${N}_x3.log 2>&1
mv artifacts/logits/xnli3_$H.npz artifacts/logits/xnli3_$N.npz
echo "${N}_done"
