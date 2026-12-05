# Scope: third task for LinguaRisk (drafted 2026-12-04, after review 17; nothing run, nothing downloaded)

## Recommendation
Add one parallel multiple-choice benchmark, **Global-MMLU-Lite** (CohereLabs/Global-MMLU-Lite, Apache-2.0, ungated). Do not attempt open-ended generative QA.

Why not open-ended QA: a conformal set over free-text answers needs candidate generation plus a semantic-equivalence rule per language, which changes the nonconformity score, multiplies the call count (sampling), and breaks the equal-budget comparison with Belebele and XNLI. It would be a different paper. Multiple choice keeps the same score s = 1 - p(true option), the same arms and the same code.

## The dataset
- 400 test + 215 dev questions per language, parallel across 23 languages (same `sample_id`), 4 options (A to D), 57 MMLU subjects, culturally sensitive and agnostic labels. Download is about 0.5 MB per language.
- Languages: our current eight are en, fr, hi, sw, es, zh, ar, th. Thai is not in the dataset. Proposed eighth language: **id** (Indonesian; same region as Thai, Latin script). The first seven stay in the same order so the nested bundles (L = 1, 2, 4, 8) keep their meaning. Alternative: ja.
- Independent unit: one question (questions are not grouped into passages). Subjects differ, so subject is the only cluster; report a subject-level check.

## What it adds that the current two tasks cannot
1. Generalisation of the joint-coverage gap and the baseline ordering to a third task type (knowledge, not reading or inference).
2. **A confirmatory test of B9 on untouched data.** B9 has only been tested on data that shaped it (Belebele, XNLI v1/v2/v3). A pre-declared test on a task nobody has looked at is the one thing that can settle the hypothesis one way or the other. A16 suggests a small effect (median -2.1%), so a null is the likelier outcome; either result is reportable.
3. A replication of A15 (usefulness criteria) and A16 (role-assignment sensitivity) on new cells.

## Design (to be frozen as addendum A17 before any scoring)
- Items: pool dev + test = 615 questions per language (use all; parallel ids). Fixed seed permutation: 150 development, 150 calibration, 315 test per cell. B4 and Bonferroni calibrate on all 300 labelled items (equal budget).
- Models: the same eight (Qwen2.5-3B, Qwen2.5-1.5B, Qwen3-1.7B, SmolLM3-3B, Granite-3.3-2B, Phi-4-mini NF4, Falcon3-3B NF4, Llama-3.1-8B NF4), same zero-shot prompt style and option-logit readout as run_logits.py, no generation.
- Calls: 615 x 8 = 4,920 per model, hard `--max-calls 4920`, 39,360 in total, one ledger line per model.
- Primary pre-declared test for B9: one-sided refit bootstrap (1,000 draws within roles) of B9 against B4 and against BS, Holm over 16 contrasts, success if B9 is smaller than B4 by more than 3% with coverage within 0.02 of B4 and Holm-significant in at least 3 of 8 models. Margin kept at 3% (the convention of A5 to A13), not tuned to A16.
- Secondary, descriptive: A14 baseline table, A15 criteria, A16 role assignments (100 per cell), all on the new cells.
- Reading rules and the "no verdict" bands are written in A17 before the first call.

## Cost and risk
- GPU: about 4,920 short prompts per model. Estimated 15 to 45 minutes per small model, 20 to 40 for Llama (NF4); about 2 to 4 hours in total if the GPU is free. Llama needs about 6.5 GB free; right now 5.0 GB is free because another session is using the card, so Llama may have to wait or go last.
- Disk: 107 GB free now, so no constraint; all eight model snapshots are already cached.
- Engineering: fetch script, prompt builder, runner (copy of run_logits_xnli.py), frozen split, `cells()` extension in run_a7_usefulness.py, then rerun a5, a6-style confirmation, a7, a14, a15, a16, make_tables. About 2 to 3 hours of work plus scoring time.
- Accuracy risk: small models are near chance in sw and id on MMLU-style questions (25% is chance with four options). Sets will then be close to full for those languages, so joint sets may be even less informative than on Belebele. That is a finding, but it limits what the usefulness analysis can show. Mitigation: report per-language accuracy and the accuracy of the first four languages only as a secondary nested bundle.
- Paper: the body is at the page limit. Adding a third benchmark needs about half a page; compress the B9 paragraph and the A16 text into the appendix to make room.

## Expected effect on the review score (realistic)
Probably 0 to +1. It answers the repeated "two benchmarks, small models" limitation and gives B9 a clean test, but it does not change the novelty position (joint max-score is PASC; learned scaling is Cleaveland et al.) or add a practical application. The reviewers' stated ceiling, "borderline positive, below clear accept", is mostly about contribution significance; a 8 may still need a concrete downstream use.

## Decisions needed
1. Dataset: Global-MMLU-Lite only (recommended), or also mMMLU (human-translated MMLU, 14 languages, larger pool) as a fourth task.
2. Eighth language: id (recommended) or ja.
3. Margin for the B9 test: 3% (recommended, convention) or 2% (matches A16 but is tuned to it).
4. GPU: run now at 5 GB free for the seven smaller models and leave Llama until the card is free, or wait.
