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
