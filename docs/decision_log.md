# Decision log
- 2026-12-02: repo scaffolded; papers fetched and title-checked (papers/extract_report.csv).
- 2026-12-02: no independent reviewer (ARIS/HKUSTDial/Codex) has been run on NOVELTY_DOSSIER.md. Statuses below are my own critical read and must not be presented as independent.

## Kill criteria
Stop the method claim if: (a) on real Belebele logits joint coverage under B2 stays within 3 pts of marginal coverage (no deterioration); (b) B4 total size is within 5% of the best oracle-scale diagnostic (nothing to gain); (c) M2 does not beat max(B6,B8) by >=5% on two model families in development. Then pivot to the multilingual diagnostic paper only if E1/E2/E8 are substantial.

## 2026-12-02 Phase 0 literature (reader-reported)
M2 incremental; write the dev objective; a Cleaveland-style baseline is needed before any real inference. Not independently reviewed yet.

## 2026-12-02 EB-v1 protocol frozen
M2 dev objective written down (docs/protocol_equalbudget_v1.md), sha256 prefix d70c514243631cc1, before any equal-budget run. Decision rule and 36-scenario grid pre-declared.

## 2026-12-02 EB-v1 primary result
M2: 1 win / 1 loss / 28 equivalent / 6 inconclusive vs the best valid normaliser at equal total budget (synthetic). Per the pre-declared rule, M2 earns no efficiency claim under this design. This does not touch the multilingual-diagnostic contribution (joint-coverage deterioration with L, per-language heterogeneity), which remains the more promising paper. Secondary sensitivities (N, dev fraction, alpha) and one post-hoc stronger-model run are in progress; their outcome carries no decision weight except to flag regimes where M2 might matter.

## 2026-12-02 EB-v1 secondary results
Pre-declared sensitivities: M2 is never worse than equivalent at N=800, loses in 6 of 36 scenarios at N=200 and 10 at dev 25% (dev-split cost is real, as the review warned). Post-hoc skill x1.5 run: M2 wins 17, loses 7, mean size 23.6 vs CL 24.8 and B4 25.1. Treated as a lead. **Next (pre-register before running):** EB-v2 = skill grid chosen to match accuracies measured on real models, N in {200, 400, 800}, same win/loss rule, then real Belebele/XNLI logits when a model is available (Phi-4-mini is cached; Belebele not yet downloaded).

## 2026-12-02 Belebele data gate (no model calls)
Downloaded 8 language files (eng_Latn, zho_Hans, spa_Latn, fra_Latn, arb_Arab, hin_Deva, swh_Latn, tha_Thai) from facebook/belebele at rev c8e56b6f (cc-by-sa-4.0), 14 MB, gitignored under data/raw/belebele/. 900 rows per language, 488 unique passages (412 with 2 questions, 76 with 1), 4 options everywhere, no empty fields. Finding: hin_Deva row order differs from English in 440 rows; matching on (link, question_number) realigns all 900, after which correct_answer_num equals English in 900/900 for every language. Rule: always join languages by (link, question_number), never by row index. Answer distribution 206/251/246/197 (majority 27.9%). Splits frozen at passage level (all languages and both questions of a passage stay together; seed 20261202): dev 270 rows / 146 passages, calib 449 / 244, test 181 / 98; split sha256 prefix 8a8c9f2ae04afb96. Files: scripts/validate_belebele.py, artifacts/manifests/belebele_validation.json, data/splits/belebele_v1.json. Caveat: 181 test items is small; the plan is to use cross-fitting over passage folds for real-logit comparisons rather than one fixed test split.

## 2026-12-02 EB-v2 protocol frozen
docs/protocol_equalbudget_v2.md sha256 prefix 11675abd58e04ae2, written while the Qwen2.5-3B logit pass was still running (no real-logit result seen). Script scripts/run_eb_v2.py. Primary cells: L=8 and L=4 at N=400, alpha=0.10; one model, one benchmark.

## 2026-12-02 EB-v2 result
Primary cells both wins for M2 (L=8 -15.7% vs CL, L=4 -9.8% vs B6), coverage 0.900-0.902; split-half replication wins in all four cells. Conditional claim earned on Qwen2.5-3B/Belebele only. Deviation: protocol promised a passage-cluster bootstrap; replaced by split-half replication (declared here). Next: second model for regime boundary (wider vs narrower skill spread), per-language-calibration deterioration with L on real logits, then decide manuscript framing.

## 2026-12-02 EB-v2 second model
Qwen2.5-1.5B: M2 gain 1-3% (equivalent/inconclusive in primary cells; never worse). The 3B win is not shown to generalise across models. Framing consequence: the efficiency result is a model-dependent finding, to be reported as such; the joint-coverage deterioration (0.625 at L=8 on 3B) is the model-independent part to check on the 1.5B logits next. Third model (different family, e.g. Falcon3-3B or granite-3.3-2b) is the next test; ledger entry first.

## 2026-12-02 EB-v2 third model and reframing
Qwen3-1.7B: M2 beats B6/SCO/CL (-7.7%, -12.1%) but ties plain max-score (-0.3%, -0.9%). Across three models: per-language calibration fails joint coverage on all (0.59-0.65 at L=8); plain max-score is a strong baseline that learned normalisers often fail to beat; M2's gain over it is -7 to -9% / -1 to -4% / <1% by model. Framing consequence: lead with the coverage failure and a joint-calibration benchmark across L and models; present M2 as a model-dependent refinement over plain max-score, not the headline. Reporting rule going forward: B4 plain max-score is the primary comparator in all tables.

## 2026-12-02 EB-v3 frozen
docs/protocol_equalbudget_v3.md sha256 prefix 854c650839b972c0: XNLI second benchmark (300 premises x 3 = 900 rows, K=3), plain max-score as headline baseline, and a pre-declared descriptive gain-predictor analysis. Written before XNLI logits were collected. Downloads approved by the user in chat: SmolLM3-3B (about 6 GB, in progress, slow) and XNLI test parquets (done).

## 2026-12-02 EB-v3 result
XNLI: M2 equivalent to everything in all primary cells; sets near-full for these small models. Coverage failure of per-language calibration reproduces (0.67-0.71 at L=8). Gain predictors: accuracy SD rho -0.83 over 6 cells but Belebele 3B vs Qwen3-1.7B have equal SD and different gains, so no single simple predictor; hypothesis only. Paper position: the robust contribution is the coverage failure plus plain max-score as a strong baseline; M2's gain is rare and model-specific.

## 2026-12-02 A1/A2: temperature scaling subsumes M2
A1 supported the prediction that scale heterogeneity explains the 3B gain. A2 (post-hoc comparator B9, same budget) is at or below M2 in 5/6 cells and below plain max-score in 5/6 (Belebele 4-9% smaller than B4). Decision: M2 is no longer the method headline. Candidate paper: benchmark of joint conformal methods for multilingual prediction sets (coverage failure of per-language calibration; plain max-score strong baseline; per-language temperature before max-score as the best simple recipe), with M2/CL/SCO as comparators. B9 is post-hoc; it must be confirmed on a model and benchmark not yet used (SmolLM3 when downloaded, or another cached model, plus a third benchmark) before it is called a result. Novelty of B9 itself is low; search for temperature-scaled / calibrated-score CP in multilingual settings is still to be done.

## 2026-12-02 neighbour check
Per-language marginal coverage is well covered by prior work (2610.37688, 2611.01370, NeurIPS 2026 poster, MT evaluation CP). Our distinguishing formulation is simultaneous coverage over translations of one item plus equal-budget joint methods. Full reads of two neighbours and direct database searches still needed.

## 2026-12-02 A3 frozen
Addendum A3 (fresh XNLI subset, B9 confirmation criterion) written before touching the data; protocol sha256 prefix 004165b42a70fa16; split xnli_v2 hash ab1eb0823f656750, zero rows overlap with xnli_v1.

## 2026-12-02 A3 result
B9 confirmed on fresh XNLI items per the pre-declared rule (2/3 models smaller than B4: -3.5%, -2.9%; 1.5B +1.5% worse; never worse than M2 by margin). Combined with Belebele (B9 below B4 in 3/3 models, 3.7-8.5%) the recipe "per-language temperature on dev, then joint max-score" is the best simple method seen so far. Scope limits: Qwen-family only; one prompt per benchmark; small effects on XNLI. Next: non-Qwen model (SmolLM3 download stalled), third benchmark, manuscript skeleton with these claims.

## 2026-12-03 A4 frozen
Non-Qwen check on SmolLM3-3B; criterion written before the full passes (hash after addendum: 0a9662eeec9ad06c).

## 2026-12-03 A4 result
SmolLM3-3B (non-Qwen): B9 below B4 on both benchmarks (-2.3% Belebele, -0.4% XNLI), not worse than M2; coverage failure of per-language calibration reproduces (0.65 / 0.68). Criterion met as written; effect sizes small. Claim scope for the paper: coverage failure (7 model x benchmark cells incl. one non-Qwen), plain max-score validity, B9 as a small usually-helpful refinement; not a large-gain method.

## 2026-12-03 full-read update
Neither 2610.37688 nor 2611.01370 does per-language temperature, joint max-score, or equal-budget comparison (about 78% read, rest summarised). B9 classified Incremental; joint-across-translations formulation Potentially novel (unverified).

## 2026-12-03 PASC
Joint max-score for NLP pipelines exists (2605.18812). Our contribution is the multilingual empirical study plus B9, not the joint construction. Read PASC fully before drafting related work.

## 2026-12-03 Independent review of draft_v0 (fresh-context sub-agent; no Codex tool available in this session) and dispositions
Findings (reviewer's, checked against the code and CSVs):
1. **Dev/calibration split was by row position** (`lab[:nd]`), so a two-question passage could straddle dev and calibration; the protocol text said dev and calibration were split by passage. Disposition: bug confirmed by reading the code. Fixed in scripts/run_eb_v2.py (dev takes whole passages until it holds >= N//2 rows). All 11 logit sets are being re-run with suffix `_pfix`; old results kept for comparison; the paper will use the fixed runs.
2. **`--half` mode did not subset `G["lg"]`** (latent B9 misindexing in half runs). Fixed in the same edit. Half runs predate B9 and were not used for B9 claims.
3. **Replicate-based CIs are not honest inference**: the 200 replicates re-partition a fixed pool; CI half-widths about 0.2 points while the per-replicate SD is 1.6-4.5 percent. The passage-cluster bootstrap promised in protocol v2 was replaced by split-half replication (logged 2026-12-02) and the draft did not say so. Disposition: accepted. The draft will state that the cluster bootstrap was not done; verdicts such as A3/A4 "criterion met" will be reported as "met under the pre-declared replicate-bootstrap rule, whose intervals reflect split randomness only", and a split-half check of B9 vs B4 on the fresh XNLI data will be added.
4. **SmolLM3 per-language coverage (0.650, 0.680) was not saved to any CSV**. Disposition: `run_perlang_real.py` now writes `artifacts/tables/perlang_coverage_<model>.csv`; being regenerated for all 8 cells.
5. **Statement errors in the draft**: "M2 is smaller than B4 only for Qwen2.5-3B Belebele" is false (M2 is also 0.3-1.2 percent smaller in other cells); "0.90 in every cell / 0.899-0.905" holds only for primary L=8 cells (B4 coverage across all alpha=0.10 cells is 0.897-0.905). Disposition: draft to be corrected after the re-run with the new numbers.
6. **Wording**: "usually helps by a few percent" covers 0.4-3.5 percent and one cell where B9 is worse; "two scaling-score baselines" is ambiguous. Disposition: reword with explicit ranges.
7. **Related work unverified / weak baselines**: accepted as stated limits (B6, SCO, CL are our adaptations; CL read through a summary). No action beyond the existing limits text.
8. `decide()` includes B9 in the comparator set after the original M2 rule: already labelled post hoc (A2).

## 2026-12-03 re-run result
After the passage-split fix every set-size comparison moved by at most 0.2 points; conclusions unchanged. Split-half check of B9 vs B4 on the fresh XNLI data agrees in sign in all 6 half-model cells.

## 2026-12-03 citation audit (partial)
11 entries verified against arXiv abstract pages and written to paper/references.bib; Cleaveland 2304.01075 is a time-series paper whose venue the page does not state (AAAI 2024 from an earlier summary is unverified); Rousseau and Messoudi is CoPA 2026. Vovk book, Qwen3, SmolLM3, Vangala poster remain unverified.
- 2026-12-04: switched target from ACL short (4 pages) to long (8 pages) because the independent-unit evidence (A5, A6, A7 usefulness map) needs space; body is about 5 pages. Codex review 3 score 4; A7 run on independent units (usefulness grid: eight-language joint sets at 0.90 are close to uninformative for these small models; B4 beats most baselines; BH exploratory).

## 2026-12-04 clarification on A11 dating (response to review 6)
Addendum A11 carries the heading date 2026-12-04, but the commit "Pre-declare A11" (aeb6040) is timestamped 2026-12-03 19:00 -0500, and Granite scoring began 19:48 the same evening, with the Belebele logits file written at 21:16. Pre-declaration before scoring is therefore verifiable from git history; the heading date was a labelling error and the protocol text was not altered. The Holm family for the A11 analyses was implemented as pooled over all models listed in each script (Belebele: five models; XNLI v3: three models), a deviation from the addendum wording (new contrasts only); the pre-declared Belebele criterion fails under both readings, but the Granite XNLI v3 B9-vs-B4 contrast (unadjusted p=0.01) would pass under the narrower family; this is disclosed in the paper's Limitations. Falcon3-3B-Instruct was not scored (GPU memory below the 7.5 GB requirement for three consecutive checks while another session used the GPU) and contributes no result.

## 2026-12-04 A13 outcome
Phi-4-mini and Falcon3-3B were scored in NF4 (bf16 does not fit while the GPU is shared). The pre-quantised Llama-3.1-8B (unsloth bnb-4bit, 5.7 GB) was downloaded but not scored: free GPU memory stayed at 1.3 to 5.0 GB against about 6.5 GB needed through four checks (03:43 to 04:20+). Disclosed in the paper's Limitations. A13 criteria (i) and (iii) failed, (ii) retained; the paper reports this.

## 2026-12-04 Llama-3.1-8B scored
Scored after review 10 as the stronger-model check named in A13 (7200 + 6400 calls, ledgered). Holm families grow to 16 (Belebele) and 12 (XNLI v3) contrasts; A13 family of four unchanged; smallest p values unchanged. Held out of A9/A12 fitting. Paper text updated to eight models, 14 cells.

## 2026-12-04 review 13 rewrite
B9 chronology moved from Results to Appendix (app:b9) with a short main-text paragraph; tab:cov gains the refit-bootstrap interval of B4 joint coverage (A14 run). No analysis changed.

## 2026-12-04 review 14 CPU-only pass
Abstract and Joint coverage lead with independent-unit coverage (median 0.90; SmolLM3 Belebele interval 0.77 to 0.88 discussed as conditional split variability); row-level B9/M2 catalogue condensed in Results (details in appendix); descriptive-convention note for A15 thresholds; untested deployment workflow sentence. No analysis changed.

## 2026-12-04 A16
Pre-declared A16 before analysis; result: averaged over role assignments B9 gives a small reduction at matched coverage, which changes the reading of the frozen-split coverage penalties (split-specific). Reported as descriptive hypothesis; conclusion wording changed from hard to beat to none of the literature-derived baselines beats it.

## 2026-12-04 review 16 wording pass
Bonferroni coverage trade-off, adaptation caveat in abstract, A16 limits stated, labelled-item counts (Belebele 100+100, XNLI v3 200+200), results.md verdicts updated. No analysis changed.
