#!/bin/bash
# Pre-declared secondary sensitivities (EB-v1) plus one post-hoc exploratory run (skillmult 1.5).
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$(dirname "$0")/.."
run() { tag=$1; shift; uv run -q python scripts/run_eb_v1.py --reps 100 --workers 8 --tag $tag "$@" > artifacts/tables/eb_v1_${tag}_stdout.txt 2>&1; }
run N200 --N 200
run N800 --N 800
run dev25 --devfrac 0.25
run alpha05 --alpha 0.05
run X1_skill1p5_POSTHOC --skillmult 1.5
echo done > artifacts/tables/eb_v1_secondary_done.txt
