# Protocol EB-v2: equal-budget joint conformal comparison on REAL cached logits (Belebele, Qwen2.5-3B-Instruct)
Written before any conformal result on real logits exists. Only the logit file's per-language accuracy may have been looked at when this was frozen (it had not been: the logit pass was still running).

## Data and scores
- Belebele, 8 languages, 900 rows (488 passages), languages joined by (link, question_number); logits from `scripts/run_logits.py` (option letters A-D, one forward pass, no generation, no tuning of prompt after the smoke run).
- p_l = softmax over the 4 letter logits, temperature 1 (fixed, not tuned). s_l = 1 - p_l(true option). Same set definition as EB-v1.
- Independent unit for splitting: passage (all rows of a passage, all languages, stay in one part). Exchangeable unit for conformal: row (semantic item). Rows from the same passage are not exchangeable-independent, so calibration rows of one passage count as one cluster in the split but the conformal rank argument treats rows as exchangeable; this is an approximation and is checked empirically through test coverage across replicates.

## Replicates
R = 200 random passage-level partitions (seed = replicate index). Per replicate: shuffle passages; the last 30% of passages are test; the first 70% give the labelled pool; take whole passages from the pool in order until N rows are reached (the last passage is truncated to hit N). N = 400 (primary), 200 (secondary). Dev = first 50% of labelled passages by order (B6, CL, M2), calibration = rest; B3, B4, B8-SCO use all labelled rows.
Language sets: L=8 (all) and L=4 = {eng_Latn, fra_Latn, hin_Deva, swh_Latn} (fixed now; spread of expected skill). alpha = 0.10 primary, 0.20 secondary.

## Methods
Identical to EB-v1 (B3, B4, B6, B8-SCO, CL, M2 with the M2 dev objective written there). No new tuning.

## Endpoints and rule
Primary: mean total set size at joint test coverage >= 1 - alpha - 0.01 (validity gate, mean over replicates). Secondary: joint coverage, worst-language coverage, empty-set rate, per-language accuracy.
Primary cells: (L=8, N=400, alpha=0.10) and (L=4, N=400, alpha=0.10). M2 is compared with the best valid comparator among {B6, B8-SCO, CL}. Paired relative size difference per replicate; percentile bootstrap over replicates (10,000). Same win / equivalent / lose definitions as EB-v1 (3% margin, 95% CI).
Limit on the CI: the 200 replicates re-partition the same 488 passages, so the CI reflects split randomness, not sampling from a population of passages. A passage-cluster bootstrap of the full 488 passages is reported as the honest width for the primary cells.
Interpretation: one model, one benchmark, two cells. A win is evidence M2 can help in this regime, not a general claim; equivalence means the extra machinery is not needed here. Secondary cells have no decision weight.
