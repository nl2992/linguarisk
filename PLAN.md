# LinguaRisk (Paper 8): plan
## Gates
1. Phase 0: summarise mandatory papers; fill comparison_matrix.csv; independent novelty review.
2. Data: download and validate; hash-pin; freeze splits by independent unit.
3. Phase 1: hardware/throughput benchmark; pilot (200 items x 8 languages x 3 model families = 4,800 forward passes (teacher-forced option logprobs, answer-order counterbalanced, all logits cached). Models: Phi-4-mini (cached) + 2 more after disk is cleared + XLM-R reference.).
4. Go/no-go per docs/decision_log.md.

## Done so far
LinguaRisk synthetic smoke (CPU): joint-coverage deterioration and M2 efficiency shape reproduced. Tests: tests/statistics/test_joint.py (max-score joint validity under fixed scales; marginal != joint; Bonferroni conservative).

## Next
Paper summaries -> data download/validation -> baseline reproduction -> pilot.

## Phase 0 status 2026-12-02
M2 incremental; write the dev objective; a Cleaveland-style baseline is needed before any real inference. See NOVELTY_DOSSIER.md. No LLM inference has been run.

Calibration: 'M2 is incremental' is a risk to test, not a verdict. Overlap with Cleaveland-style learned scales is normal for conformal work; the paper can rest on the multilingual diagnostic plus an honest equal-budget efficiency comparison. Test: M2 vs B6, B8 and a Cleaveland-style baseline at equal labelled budget, split by passage, on synthetic then real logits.

## Update after EB-v1
Equal-budget synthetic comparison done: M2 is not distinguished at base strength (N=400), is penalised at small N, and shows a possible edge in a stronger-model regime (post hoc). Next: (1) download Belebele (cc-by-sa-4.0, HF facebook/belebele rev c8e56b6f) and validate alignment/answer labels; (2) one cached-logit pass with Phi-4-mini on the 8 languages to measure real per-language accuracies and score distributions; (3) pre-register EB-v2 on matched skills, then real logits. LLM stage needs a hard --max-calls and a ledger entry first.

## Update: Belebele gate passed
Data downloaded, aligned (Hindi needed key-join), splits frozen. Next: Phi-4-mini cached-logit pass (900 items x 8 languages = 7,200 forward passes; set hard --max-calls 7,200 and write the ledger entry first), then pre-register EB-v2.

## Update after EB-v2 (3B win; 1.5B gain only 1-3%, model-dependent)
M2 beats the strongest normalisers on real Qwen2.5-3B logits (both primary cells, replicated across passage halves). Next: (a) joint-coverage deterioration under per-language calibration on real logits (cheap, same logits); (b) second cached model with a narrower skill spread for the regime boundary (ledger entry + cap first; candidates already cached: Qwen2.5-1.5B, Qwen3-1.7B, Falcon3-3B); (c) design Fig. 1 using the figures4papers Misc schematics.

## Update after three real models
Contribution ordering: (1) per-language calibration fails joint coverage on real multilingual logits (3 models, 0.59-0.65 at L=8); (2) plain max-score is a strong baseline; (3) M2 gives a model-dependent gain (7-9% on Qwen2.5-3B, <1% on Qwen3-1.7B). Next: a model from a different family (disk is now 54 GB, so a download is feasible; needs user-visible ledger and size note), XNLI as a second benchmark, and a pre-registered test of what predicts M2's gain (per-language score sharpness / heterogeneity), then Fig. 1 per figures4papers Misc schematics.

## Status 2026-12-02 (late)
Done: Belebele + XNLI logits for 3 Qwen models, EB-v2 and EB-v3, coverage-failure curves, gain predictors (descriptive), Fig. 2. Pending: SmolLM3-3B download (slow CDN; about 1.6 of 6 GB) for a non-Qwen model; Fig. 1 schematic; a controlled manipulation for M2 gain (per-language temperature); adaptation caveats for CL and SCO; novelty dossier update for LinguaRisk; no manuscript yet.

## Update after A1/A2
Headline moves from M2 to a benchmark plus the recipe "per-language temperature on dev, then joint max-score" (B9, post-hoc). Next: (1) confirm B9 vs M2 vs B4 on a pre-registered held-out model/benchmark (non-Qwen when SmolLM3 finishes; otherwise a third benchmark such as MGSM/Global-MMLU subset with the same cached models); (2) novelty search for temperature-scaled conformal sets in multilingual settings; (3) Fig. 1 schematic.

## Status 2026-12-03
Draft prose v0 in paper/draft_v0.md (abstract, intro, setting, experiments, results, limits). Pending: humanizer pass, independent review (Codex 6.1 medium), citation audit (all keys unverified), LaTeX build with the ACL template (not present locally), PASC and neighbours cited as method lineage, one more model family if possible.
