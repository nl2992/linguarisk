# Results

## Current verdicts (read this first; later sections are chronological and some earlier ones are superseded)
Canonical sources: the committed logits in artifacts/logits, the CSVs in artifacts/tables (a5, a6, a7, a8, a9, a10, a12 and the eb_v2 pfix files), and paper/main.tex. Rerun the CPU analyses with `python scripts/reproduce.py`.
- Per-language conformal calibration misses joint coverage (0.51 to 0.74 at L=8, alpha 0.10 on independent units; 0.59 to 0.71 on the row-level grid): established in all eight models (14 independent-unit cells).
- Plain joint max-score (B4) holds joint coverage near 0.90 on average (A16: 0.894 to 0.905 per cell over 100 role assignments; single splits 0.83 to 0.93). No literature-derived baseline tested beats it in size; Bonferroni is larger but buys about three points of coverage. A16 (descriptive, same pools) shows B9 about 2% smaller at matched coverage in 13/14 cells; still not a confirmed result.
- Per-language temperature (B9): small, inconsistent size reductions; NOT confirmed on independent units (A5, A6) nor in a new family (A11 Granite: Belebele criterion fails; XNLI v3 -3.8% is significant only under the narrower, non-pre-declared Holm family).
- Eight-language joint sets at 0.90 are rarely short in every language for these 1.5B to 8B models (at most two options in every language for 0 to 9.4% of items; B4 still removes 0.2 to 1.6 options per item and language).
- Usefulness is predictable by bundle: the weakest-language predictor beats language-count-only (A9) but a development plug-in feature (a fitted regression with the plug-in estimate as covariate, A12) is more accurate, so the weakest-language claim is a proxy only.
- Falcon3-3B and Phi-4-mini (4-bit NF4) were scored under A13: B9 still unconfirmed (Phi Belebele -13.8%, p=0.013 vs Holm threshold 0.0125, coverage 0.82 vs 0.88), predictor fails on Phi XNLI v3. Llama-3.1-8B (4-bit NF4, scored 2026-12-04 under A13 once GPU memory freed, no code or criteria changes): B9 vs B4 Belebele +0.9% (CI -12.1 to +16.9, p 0.50), XNLI v3 -6.4% (CI -9.3 to +3.2, p 0.07, coverage 0.87 vs 0.93); no Holm rejection; B4 le2 at L=8 0.094 (Belebele), 0.088 (XNLI v3); PL joint coverage 0.58/0.72. A14 now covers 14 cells: B3 larger 14/14, B6 10/14, B8 12/14, CL smaller 6/14, M2 smaller 11/14, no interval excluding zero; only 'smaller' verdict remains Granite XNLI v3 B9. Holm families: see appendix and docs/decision_log.md.
- The sections below titled SYNTHETIC or smoke are historical simulation results and are not evidence about real models.


Synthetic aligned scores (SMOKE ONLY; not evidence about real models), alpha=0.10, 100 reps, n_cal=n_dev=200. L=8 languages: marginal-calibrated B2 gives joint coverage 0.712 (worst-language 0.876) vs 0.90 target; B4 0.901 at total set size 28.03; B6 25.35; **M2 24.92 (-11.1% vs B4)**; Bonferroni 27.54 (over-covers at 0.956). Artifact: artifacts/tables/pilot_smoke_synthetic.csv. Total sizes near 32 mean sets are close to the full option list: the synthetic skills are low; real efficiency is an open question.

## EB-v1 primary result (SYNTHETIC; protocol docs/protocol_equalbudget_v1.md, hash in decision_log.md)
N = 400 total labelled items, dev 50% for B6/CL/M2, alpha = 0.10, 36 scenarios x 100 paired replicates, 2,000 test items per replicate. Artifacts: artifacts/tables/eb_v1_raw_primary.csv, eb_v1_decision_primary.csv.

Mean over all scenarios (joint coverage / mean total set size):
B3 Bonferroni 0.939 / 32.71; B4 max-score 0.900 / 31.34; B6 dev-normalised 0.900 / 31.27; B8-SCO 0.903 / 31.01; CL (Cleaveland-style) 0.900 / 30.96; **M2 0.900 / 30.64**. All joint-coverage targets met; Bonferroni and SCO are conservative.

Pre-declared decision rule applied to M2 vs the best valid comparator in each scenario (+/-3% equivalence margin): **win 1, loss 1, equivalent 28, inconclusive 6**. The rule's band for "wins < 6" is: M2 is not distinguished from the normalisers under this design. The one win (L=4, rho=0, mixed profile, -4.8% vs B6) and the one loss (L=4, rho=0.9, homogeneous, +3.3% vs B8-SCO) are single scenarios of 36.

Reading: on average M2 is about 1% smaller than the best normaliser (CL 30.96, SCO 31.01), which is inside the margin. Plain max-score is only about 2.2% larger than M2 and 1.2% larger than CL, so **the premise that standard joint calibration is materially inefficient is not met in this synthetic grid** (go/no-go item 2). The grid has per-language top-1 accuracy of about 0.38 to 0.84 at L=8 (base skills), and sets near the full option list because 90% joint coverage over 4-16 languages needs wide sets.
Not shown: whether real LLM logits (heavier tails, discrete confusions, language families) behave differently. Synthetic results are plumbing and a first design check, not evidence about models.

## EB-v1 secondary sensitivities (SYNTHETIC; pre-declared, no decision weight) and one post-hoc run
Mean total set size over the 36 scenarios (all methods keep joint coverage within about 0.903 of target; M2 coverage 0.899-0.950 as targeted). Outcome counts are M2 vs the best valid normaliser per scenario, +/-3% margin.

| Run | B4 | B6 | B8-SCO | CL | M2 | win / equiv / inconclusive / loss |
|---|---|---|---|---|---|---|
| primary N=400, dev 50%, alpha .10 | 31.34 | 31.27 | 31.01 | 30.96 | 30.64 | 1 / 28 / 6 / 1 |
| N=200 | 31.42 | 31.87 | 31.55 | 31.38 | 31.35 | 1 / 22 / 7 / 6 |
| N=800 | 31.31 | 30.80 | 30.69 | 30.78 | 30.28 | 1 / 35 / 0 / 0 |
| dev 25% (N=400) | 31.34 | 31.82 | 31.01 | 31.18 | 31.19 | 1 / 20 / 5 / 10 |
| alpha .05 (N=400) | 33.52 | 34.00 | 33.17 | 33.23 | 32.93 | 1 / 32 / 2 / 1 |
| **POST HOC** skill x1.5 (N=400) | 25.11 | 26.05 | 25.51 | 24.77 | **23.62** | **17** / 8 / 4 / 7 |

Reading (not pre-declared for the last row): M2 has a small, steady edge once the labelled budget is large enough to pay for its dev split (N=800: about 1.3% below the best normaliser, never worse), is penalised when the budget is small or the dev share is small (N=200: 6 losses; dev 25%: 10 losses), and in the post-hoc more-informative-model regime it is about 4.7% below CL and 6% below B4 on average, winning 17 of 36 scenarios and losing 7. Under the original rule's wording (wins >= 12 and losses <= 6) that row would just miss on losses (7 > 6). The post-hoc run was chosen after seeing that the base grid showed little room, so it is a hypothesis for a confirmatory test, not a result.

Consequence: the equal-budget claim is **regime-dependent, not absent**. The base protocol's verdict stands (no efficiency claim at N=400 with base-strength models), and there is a specific, testable regime (informative models, enough labelled items) where M2 may matter. Real logits decide whether that regime is where Belebele models live.

## EB-v2 real-logit result (Qwen2.5-3B-Instruct on Belebele, 8 languages; protocol docs/protocol_equalbudget_v2.md)
Real per-language top-1 accuracy (900 items): eng 0.886, zho 0.843, fra 0.850, spa 0.824, arb 0.796, tha 0.766, hin 0.592, swh 0.414. This is a much wider skill spread than most of the synthetic grid. Logit pass: 7,200 calls, one model, uncalibrated softmax at temperature 1.

Primary cells (alpha 0.10, N=400, 200 passage-level replicates; sizes are mean total set size over languages; every method kept joint test coverage 0.899-0.929 except where noted conservative):

| cell | B3 | B4 | B6 | B8-SCO | CL | M2 | M2 vs best of {B6,SCO,CL} | M2 vs B4 |
|---|---|---|---|---|---|---|---|---|
| L=8 | 25.67 | 24.67 | 28.16 | 29.12 | 27.26 | **22.88** | -15.7% (vs CL), win | -7.2% |
| L=4 (eng, fra, hin, swh) | 11.75 | 11.93 | 12.20 | 13.12 | 12.46 | **10.92** | -9.8% (vs B6), win | -8.5% |

M2 joint coverage 0.900-0.902. Secondary cells: N=200 wins both (-7.2% L=4, -12.9% L=8); alpha 0.20 N=400 L=8 wins (-15.0%), L=4 equivalent. Split-half replication on disjoint passage halves (N=200, alpha .10): wins in all four half x L cells (-8.2% to -12.6%), M2 coverage 0.902-0.905.

Reading: under the pre-declared rule M2 wins both primary cells, so it earns a conditional efficiency claim on this model and benchmark. The advantage is larger than anything in the synthetic grid (EB-v1 primary: 1 win in 36), consistent with the post-hoc lead that a wide spread of per-language skill is the regime where learned scales pay. Plain max-score B4 is the strongest simple baseline (not in the protocol's comparator set by design); M2 is still 7-8% below it. Learned-scale rivals B6, SCO and CL were worse than plain max-score here, which is itself informative: their dev-stage cost or conservativeness outweighs any gain.
Limits: one model, one benchmark, one prompt; bootstrap CIs across replicates only reflect split randomness (the replicates re-partition the same 488 passages), so the split-half replication is the honest robustness check and is smaller in scale; CL and SCO are adaptations of the cited methods; sets of size about 23 total across 8 languages (about 2.9 of 4 options per language) are not useful sets at 0.90 joint coverage, so the practical value is relative, not that these sets are good. The joint-coverage deterioration of per-language calibration with L is not yet shown on real logits.
Not yet done: a second model (a weaker or more uniform one, to see where the advantage disappears), per-language calibration check on real logits, and the claim against the exact Cleaveland et al. implementation.

## Joint-coverage deterioration on real logits (scripts/run_perlang_real.py; Qwen2.5-3B, N=400, alpha 0.10, 200 passage-level replicates)
Per-language marginal calibration gives joint coverage 0.900 (L=1), 0.851 (L=2), 0.719 (L=4), 0.675 (L=6), 0.625 (L=8), against a 0.90 target; max-score joint calibration holds 0.899-0.900 at every L. Language order is fixed (eng, fra, hin, swh, spa, zho, arb, tha), so the L=4 row is the same four languages as the L=4 primary cell. The synthetic smoke gave 0.71 at L=8; the real logits are worse (0.625), likely because errors are positively but imperfectly dependent across languages. One model; the dependence structure is that model's.

## EB-v2 second model: Qwen2.5-1.5B-Instruct (same protocol, same prompt; 7,200 calls)
Accuracy: eng 0.803, zho 0.772, fra 0.766, spa 0.723, arb 0.684, tha 0.648, hin 0.480, swh 0.357 (similar spread to the 3B model, about 8-10 points lower).
Primary cells (alpha 0.10, N=400): L=8 M2 25.98 vs CL 26.47 (-1.8%, equivalent), vs plain max-score 26.31 (-1.2%); L=4 M2 12.18 vs B6 12.57 (-2.8%, inconclusive: CI [-3.7%, -2.0%] straddles the 3% margin), vs max-score 12.72 (-4.2%). Alpha 0.20 L=8: win (-3.9%); L=4 equivalent. N=200: L=4 win (-3.1%), L=8 equivalent (-1.7%). M2 coverage 0.900-0.904 throughout.
Reading: M2 is never worse and always at or slightly below the best comparator, but with this model the gain is within the 3% equivalence margin in the primary cells. Under the pre-declared rule the 1.5B model gives one inconclusive and one equivalent primary cell. So the efficiency claim is **model-dependent**: about 10-16% on Qwen2.5-3B, about 1-3% on Qwen2.5-1.5B. Skill spread alone does not explain it (the two spreads are similar); a plausible, untested factor is how sharp or well-separated the softmax scores are across languages for the stronger model. A third cached model of another family would show whether the 3B result is typical or specific.

Joint-coverage deterioration also appears on the 1.5B logits: per-language calibration gives 0.901, 0.859, 0.741, 0.698, 0.651 at L = 1, 2, 4, 6, 8 (max-score 0.901-0.902 throughout). It reproduces on both models, so this part does not depend on which model is used.

## EB-v2 third model: Qwen3-1.7B (thinking off; same protocol, 7,200 calls) and a cross-model summary
Accuracy: eng 0.809, zho 0.780, fra 0.788, spa 0.779, tha 0.692, arb 0.689, hin 0.548, swh 0.353.
Primary cells (alpha 0.10, N=400): L=8 M2 25.18 vs best protocol comparator B6 28.68 (-12.1%, win) but vs plain max-score B4 25.27 (-0.3%); L=4 M2 11.66 vs B6 12.69 (-7.7%, win) vs B4 11.77 (-0.9%). Coverage 0.903 for M2.
Per-language calibration joint coverage: 0.903, 0.849, 0.708, 0.648, 0.587 at L = 1, 2, 4, 6, 8 (max-score 0.902-0.905).

**Cross-model summary, primary cells (N=400, alpha 0.10), M2 size relative to:**

| model | L | best of {B6, SCO, CL} | plain max-score B4 |
|---|---|---|---|
| Qwen2.5-3B | 8 | -15.7% | -7.2% |
| Qwen2.5-3B | 4 | -9.8% | -8.5% |
| Qwen2.5-1.5B | 8 | -1.8% | -1.2% |
| Qwen2.5-1.5B | 4 | -2.8% | -4.2% |
| Qwen3-1.7B | 8 | -12.1% | -0.3% |
| Qwen3-1.7B | 4 | -7.7% | -0.9% |

Reading, with the protocol's own comparator set being the pre-declared decision: M2 wins or is within margin of the three normalisers in every cell and is never worse. But a pattern the protocol did not foreground is visible: **the three learned-scale baselines (dev-normalised, SCO, Cleaveland-style) are generally larger than plain max-score on real logits**, so a "win over the best normaliser" can be mostly a win over methods that underperform the simplest joint method. Against plain max-score, M2's gain is substantial on Qwen2.5-3B (7-9%), modest on 1.5B (1-4%), and negligible on Qwen3-1.7B (under 1%). The honest summary is: (1) joint calibration is required (per-language coverage falls to 0.59-0.65 at L=8 on all three models), (2) plain max-score is a strong, simple joint baseline, (3) learned scales add a model-dependent gain over it, large on one of three models. Plain max-score was left out of the pre-declared comparator set by design (it has no dev stage); it should be the headline baseline in the paper.

## EB-v3: XNLI second benchmark (protocol docs/protocol_equalbudget_v3.md, hash 854c650839b972c0; 900 rows = 300 premises x 3, K=3, 8 languages; 3 Qwen models; 21,600 calls)
Accuracy by language (Qwen2.5-3B): en 0.804, fr 0.743, es 0.722, zh 0.672, ar 0.644, th 0.620, hi 0.513, sw 0.439. Qwen2.5-1.5B: 0.33-0.56 (near chance outside English and Chinese), Qwen3-1.7B: 0.34-0.59.
Primary cells (alpha 0.10, N=400): M2 vs plain max-score B4 is +0.3% / +0.4% / -0.8% (L=8, three models) and within 1-2% at L=4; against the best learned normaliser -0.2% to -2.1%. Every primary cell is "equivalent" under the pre-declared rule. Sets are near the full option list (about 22 of 24 option-slots at L=8): the models give little information on this prompt, so no calibration method can shrink them much. M2 coverage 0.899-0.902.
Per-language calibration joint coverage at L=8 on XNLI: 0.710 (3B), 0.677 (1.5B), 0.671 (Qwen3-1.7B); joint max-score holds 0.899-0.901. So the coverage failure reproduces on a second benchmark with a different label space.

## Gain-predictor analysis (pre-declared; descriptive; n = 6 model x benchmark cells; scripts/analyse_gain_predictors.py)
g = M2 size / B4 size - 1 at L=8, N=400, alpha 0.10: Belebele -7.2%, -1.2%, -0.3% (Qwen2.5-3B, 2.5-1.5B, Qwen3-1.7B); XNLI +0.3%, +0.4%, -0.8%.
Spearman correlation of g with: SD of per-language accuracy -0.83; mean softmax sharpness -0.43; SD of sharpness -0.09; mean cross-language score correlation +0.54. With 6 cells these are hypotheses only. The accuracy-spread signal is in the direction the mechanism suggests (more heterogeneous languages leave more room for per-language scales) but the one strong cell (Belebele Qwen2.5-3B) drives it, and accuracy SD does not separate Belebele Qwen3-1.7B (similar SD 0.147, gain under 1%) from Qwen2.5-3B (0.151, gain 7%). So spread of accuracy alone does not explain it. A controlled manipulation (per-language temperature scaling, or truncating languages) is the right next test.

Figure 2 (data plot, `figures/fig2_coverage_gain.{pdf,png}`, `scripts/make_fig_coverage.py`, values in `artifacts/tables/fig2_coverage_curves.csv`): (a) joint coverage of per-language calibration vs L for 6 model x benchmark cells; (b) M2 size vs plain max-score at L=8, N=400, with the 3% equivalence band. Figure 1 (process schematic) is not drawn yet; it must be modelled on the figures4papers Misc images after viewing them.

## Addendum A1 (temperature manipulation, not equal budget) and A2 (equal-budget comparator B9); protocol hash after addenda 5bf642456b50f193
A1 (T_l fitted on extra labelled passages, Belebele, evaluation on the other two thirds of passages; L=8, N=400, alpha 0.10): plain max-score shrinks from 24.13 to 22.35 (-7.3%) on Qwen2.5-3B, 26.48 to 25.76 (-2.7%) on Qwen2.5-1.5B, 24.98 to 23.70 (-5.1%) on Qwen3-1.7B. M2/B4 goes from -5.9% (raw) to +2.1% (scaled) on Qwen2.5-3B, -0.3% to +1.8% on 1.5B, +0.7% to +0.4% on Qwen3-1.7B. The prediction written beforehand (scale heterogeneity explains the 3B gain) is supported for that model: with per-language temperatures the M2 edge vanishes.
A2 (post-hoc, written after A1): B9 = per-language temperature fitted on the dev half of the same budget, then plain max-score on the calibration half. L=8, N=400, alpha 0.10, mean total set size; B9 joint coverage 0.900-0.905 in every cell:

| benchmark | model | B4 | M2 | B9 | B9 vs M2 | B9 vs B4 |
|---|---|---|---|---|---|---|
| Belebele | Qwen2.5-3B | 24.67 | 22.88 | 22.58 | -1.3% | -8.5% |
| Belebele | Qwen2.5-1.5B | 26.31 | 25.98 | 25.34 | -2.5% | -3.7% |
| Belebele | Qwen3-1.7B | 25.27 | 25.18 | 23.99 | -4.7% | -5.1% |
| XNLI | Qwen2.5-3B | 22.04 | 22.09 | 21.54 | -2.5% | -2.3% |
| XNLI | Qwen2.5-1.5B | 20.93 | 21.01 | 21.10 | +0.4% | +0.8% |
| XNLI | Qwen3-1.7B | 22.26 | 22.08 | 21.61 | -2.1% | -2.9% |

Reading: at equal budget, per-language temperature scaling followed by plain max-score is at least as small as M2 in 5 of 6 cells (equal within 0.5% in the sixth) and smaller than plain max-score in 5 of 6. The simple recipe subsumes most of M2's gain: most of what M2's learned scales were doing on these models is rescaling languages whose probabilities are on different scales. B9 was added after A1 was seen, so this is a post-hoc comparison; its status is a hypothesis to be confirmed on a model and benchmark not used so far. Differences between B9 and M2 of 1-3% are near the 3% margin and were not tested with the confirmatory rule.
Implications: (1) M2 as a stand-alone method is not supported as the contribution; (2) a practical, cheap pipeline (per-language temperature on dev, then joint max-score) looks useful, but per-language temperature scaling and conformal prediction on rescaled scores are each established ideas, so novelty is limited to the benchmark finding and the equal-budget study of their combination for multilingual joint coverage (UNVERIFIED until the novelty dossier search covers temperature-scaled CP specifically).

Figure 1 (schematic, `figures/fig1_schematic.{pdf,png}`, `scripts/make_fig1_schematic.py`): DRAFT, hand-composed after viewing the four figures4papers Misc images. It depicts the B9 recipe (per-language temperature on dev, one joint threshold on calibration), post-hoc but confirmed on fresh XNLI items by A3 (small effects, Qwen only); the right-hand grid is a labelled toy and the 0.63 / 0.90 numbers are measured (Qwen2.5-3B, Belebele, L=8). Revise the banner and panel a if A3 does not confirm B9.

## A3: fresh-data confirmation of B9 (XNLI subset v2: 300 new premises, 900 rows; protocol hash 004165b42a70fa16; 21,600 calls; scripts/analyse_a3.py)
L=8, N=400, alpha 0.10, mean total set size; B9 joint coverage 0.900-0.904.

| model | B4 | M2 | B9 | B9 vs B4 [95% CI over replicates] | B9 vs M2 |
|---|---|---|---|---|---|
| Qwen2.5-3B | 22.34 | 22.05 | 21.56 | -3.5% [-3.7, -3.3] | -2.2% |
| Qwen2.5-1.5B | 21.01 | 21.19 | 21.33 | +1.5% [+1.3, +1.8] | +0.6% |
| Qwen3-1.7B | 22.38 | 22.38 | 21.73 | -2.9% [-3.1, -2.6] | -2.9% |

Criterion (i) B9 smaller than B4 with CI below 0 in at least 2 of 3 models: met (2 of 3). Criterion (ii) B9 not worse than M2 by 3% with CI above 0 in any model: met. **B9 is confirmed on fresh XNLI items under the pre-declared rule.**
Qualifications: the effects are small (about 3%); in Qwen2.5-1.5B, B9 is 1.5% worse than plain max-score (near-chance accuracy outside English and Chinese, so per-language temperatures are poorly determined from N/2 = 200 dev rows); CIs reflect split randomness over the same 300 premises, not sampling of new premises; same benchmark, same models, same prompt as the finding it confirms, so it supports "the effect is not an artefact of the first 300 premises" but not transfer to other models or benchmarks.

## A4: non-Qwen check, SmolLM3-3B (rev a07cc9a0; 14,400 calls; criterion frozen before the full passes)
Accuracy Belebele: eng 0.834, zho 0.800, fra 0.786, spa 0.769, arb 0.747, tha 0.679, hin 0.607, swh 0.366; XNLI: en 0.574 down to sw 0.371.
L=8, N=400, alpha 0.10, mean total set size (B9 coverage 0.900-0.903):

| benchmark | B4 | M2 | B9 | B9 vs B4 [95% CI over replicates] | B9 vs M2 |
|---|---|---|---|---|---|
| Belebele | 23.53 | 23.78 | 23.00 | -2.3% [-2.7, -1.8] | -3.1% [-3.7, -2.5] |
| XNLI v1 | 20.90 | 21.02 | 20.82 | -0.4% [-0.6, -0.1] | -1.0% [-1.2, -0.7] |

Per-language calibration joint coverage at L=8: 0.650 (Belebele), 0.680 (XNLI); joint max-score 0.901 / 0.900. The coverage failure reproduces on a non-Qwen model.
A4 verdict as written: B9 transfers on both benchmarks (CI below 0 against B4, not worse than M2). Qualification: the XNLI gain is 0.4%, within noise of practical relevance and far inside the 3% equivalence margin, so "transfers" there means "does not hurt and is marginally smaller", not a useful gain. The Belebele gain (2.3%) is also below the 3% margin. One non-Qwen model of one family; CIs reflect split randomness only.

## Cumulative B9 vs plain max-score at L=8, N=400, alpha 0.10 (post-hoc recipe; fresh-data confirmation A3 on XNLI v2)
Belebele: Qwen2.5-3B -8.5%, Qwen2.5-1.5B -3.7%, Qwen3-1.7B -5.1%, SmolLM3-3B -2.3%. XNLI: v1 -2.3%, +0.8%, -2.9%, SmolLM3 -0.4%; v2 (fresh) -3.5%, +1.5%, -2.9%. Direction is mostly favourable and magnitude is 0-9%; largest on Belebele, near zero where models are near chance. Honest summary: a cheap, valid, usually-helpful refinement of plain max-score, not a large effect.

## Re-run after the dev/calibration passage-split fix (2026-12-03; suffix _pfix; scripts/run_all_pfix.sh)
All 11 logit sets re-run with dev and calibration split by whole passages. B9 vs B4 at L=8, N=400, alpha 0.10 (new): Belebele -8.6, -3.7, -5.2, -2.3; XNLI v1 -2.3, +0.8, -3.0, -0.4; XNLI v2 (fresh) -3.5, +1.5, -2.9. Largest change from the earlier numbers: 0.2 points. M2 vs B4: -7.2, -1.3, -0.4, +0.9 (Belebele), +0.2, +0.3, -0.8, +0.5 (XNLI v1), -1.3, +0.8, -0.0 (XNLI v2). Coverage at the primary L=8, N=400 cells: B4 0.899-0.902, B9 0.899-0.904, M2 0.898-0.904; across all alpha 0.10 cells: B4 0.897-0.905, B9 0.897-0.913, M2 0.897-0.913.
A3 re-evaluated on the fixed runs: B9 vs B4 -3.5% [-3.8, -3.3], +1.5% [+1.3, +1.7], -2.9% [-3.2, -2.7]; criterion met as before (under the replicate-bootstrap rule only). Split-half check on XNLI v2 (N=200, L=8, B9 vs B4, per half): Qwen2.5-3B -1.7%, -2.9%; Qwen2.5-1.5B +2.0%, +2.0%; Qwen3-1.7B -1.2%, -2.5%. Same signs as the full-sample results in all six half-model cells.
Gain predictors recomputed with 8 cells (Spearman of g = M2/B4 - 1 at L=8): accuracy SD -0.67, mean sharpness -0.69, SD of sharpness +0.43, mean cross-language score correlation +0.60. Descriptive only.
Per-language calibration joint coverage CSVs: artifacts/tables/perlang_coverage_<model>.csv for all 8 cells.

## A5 independent-unit ablation (2026-12-04; protocol_equalbudget_v3.md Addendum A5; artifacts/tables/a5_ablation.csv)
Pre-declared criterion (>= 2 of 4 Belebele models with B9 > 3% smaller than B4 and smaller than shared-temperature BS, Holm-adjusted bootstrap p < 0.05): NOT MET (0 of 4). Point estimates, primary assignment: B9 vs B4 = -8.3, -5.3, -11.2, -1.8 percent (Qwen2.5-3B, Qwen2.5-1.5B, Qwen3-1.7B, SmolLM3-3B), CIs wide (e.g. -33.6 to +9.1). Sensitivity medians over 19 further role assignments: B9 vs B4 -9.7, -2.6, -3.7, -2.8; BS vs B4 +2.4, +1.5, +1.9, +1.5. XNLI mixed (Qwen2.5-1.5B and SmolLM3 positive). Reading: suggestive that per-language heterogeneity, not temperature scaling in general, drives the effect; not established. N=200 independent items is a small budget.

## A6 untouched independent-unit confirmation (2026-12-04; Addendum A6; artifacts/tables/a6_primary.csv, a6_grid.csv)
XNLI v3, 800 premises, one hypothesis each; 400 labelled (200 dev + 200 cal), 400 test; L=8, alpha=0.10. NULL: B9 vs B4 size -0.84% (95% CI -3.85 to +3.04) for Qwen3-1.7B and -0.36% (-3.76 to +5.09) for SmolLM3-3B; B9 vs BS -2.35% and +0.16%; no Holm-adjusted contrast significant; no reduction above 3%. Coverage B4/B9: 0.875/0.898 and 0.898/0.915. Options removed per item and language (of 3): B4 0.25/0.38, B9 0.28/0.38; full-set frequency B4 0.77/0.67, B9 0.74/0.66; items with at most two options in every language: 0.000-0.022 (B4), 0.000 (B9). Per the protocol, a null narrows the claim and triggers no further search on these models. Reading: on independent units at N=400 the B9 gain on XNLI is not distinguishable from zero; Belebele evidence is the A5 N=200 point estimates (also not significant).

## A7 usefulness grid (2026-12-04; Addendum A7; artifacts/tables/a7_grid.csv, a7_ci_L8_a10.csv)
Independent units (Belebele one item per passage, 4 models; XNLI v3, 2 models). At alpha=0.10, B4 joint sets have at most two options in every language for 35 to 100 percent of items at L=1 or 2 but 0 to 2.2 percent at L=8; at L=8, 37 to 77 percent of item-language pairs get the full option list. Per-language calibration (PL) looks tighter (up to 25 percent at L=8) because it reaches only 0.51 to 0.70 joint coverage. BH (T_l^0.5 * T_shared^0.5, exploratory) within 0.7 in mean total set size of B9 in all six cells. Descriptive only; no significance claim.

## A8 language-subset map (2026-12-04; Addendum A8; artifacts/tables/a8_subsets.csv, a8_summary.csv)
B4 usefulness depends on composition: for Qwen2.5-3B on Belebele the share of items with at most two options in every language ranges 0.03 to 0.93 over the 28 pairs and 0.01 to 0.52 over the 70 four-language subsets; the median at eight languages is 0.01. Within-size Spearman of that share with development weakest-language accuracy: 0.71 to 0.96 (pairs), 0.81 to 0.92 (fours) across the six cells; with development score correlation 0.22 to 0.89. Partly mechanical (weak languages force large sets). Descriptive; joint coverage of B4 ranges 0.79 to 0.94 across subsets (single frozen split).

## A9 held-out bundle predictor and A10 APS comparison (2026-12-04; artifacts/tables/a9_predictor.csv, a10_aps.csv)
A9 (leave-one-cell-out OLS, 500 item bootstraps): MAE of predicted at-most-two share falls from 0.08-0.31 (language count only, P0) to 0.04-0.16 with weakest-language dev accuracy (P1); bootstrap CI below zero in 5 of 6 cells at sizes 1, 2 and 4 (failure: XNLI v3 SmolLM3, where MAE rises); P2 (adding dev score correlation) 5 of 6 at sizes 1 and 2, 4 of 6 at size 4. Pre-declared criterion (>= 4 of 6): met for both. Exploratory; cells share items; partly mechanical.
A10 (Belebele independent units): APS non-randomised joint sets are 15 to 47 percent larger than the probability-score B4 (mean total 30.7 to 31.3 of 32 options), with coverage 0.92 to 0.98; temperatures (shared or per-language) change APS sizes by under 0.6. Fitted-temperature CV across languages 0.33 to 0.67; bootstrap SD of log T 0.13 to 0.23. B9's gain is specific to the probability score here.

## A11 (Granite-3.3-2B, scored 2026-12-03; Falcon3-3B not scored, GPU memory unavailable)
- A5 Belebele: B9 vs B4 -5.8% (95% CI -14.3 to +4.5), vs BS -9.6% (p=0.043 unadjusted); no Holm-adjusted contrast significant; 0 of 5 Belebele models meet the A5 criterion. Criterion (i) of A11 not met: B9 not confirmed in a new family.
- A6-style XNLI v3: B9 vs B4 -3.8% (CI -9.1 to -0.5, p=0.01), vs BS -3.3% (p=0.04); Holm over the six contrasts (three models) not significant.
- A7: at L=8, alpha 0.10, B4 has at most two options in every language for 0.0% (Belebele) and 2.5% (XNLI v3) of items; per-language calibration reaches joint coverage 0.590 and 0.660.
- A9: predictor fitted on the six earlier cells only; Granite cells, P1 beats P0 with CI below zero at sizes 1, 2, 4 on both benchmarks (Belebele 4: -0.011, CI -0.019 to -0.004). Criterion (ii) met for the one new model scored.

## A12 (predictor baselines, item-disjoint targets; artifacts/tables/a12_predictor.csv)
Criterion not met: P1 (weakest-language dev accuracy) beats P0 and P3 (mean dev accuracy) in Belebele cells and both Granite cells at sizes 2 and 4, but P4 (development plug-in with calibration-fitted threshold) has lower MAE than P1 in all Granite cells and sizes (Belebele size 2: 0.046 vs 0.155; XNLI v3 size 2: 0.033 vs 0.113). The weakest-language claim is therefore reported as a cheap proxy, not a specific finding. XNLI v3 Qwen3/SmolLM3 cells remain exceptions to P1 beating P0/P3.

## A13 (Phi-4-mini NF4, Falcon3-3B NF4; Llama-3.1-8B not scored: GPU memory never available)
- Models are 4-bit NF4; no NF4 vs bf16 comparison is claimed.
- Criterion (i) NOT met: Belebele B9 vs B4 Phi -13.8% (CI -19.7 to -1.4, p=0.013), Falcon -3.4% (p=0.058); vs BS p=0.146 and 0.050. Holm over the four new contrasts: smallest p 0.013 > 0.0125. Phi B9 joint test coverage 0.816 vs B4 0.882 (single split). XNLI v3: Phi +3.3%, Falcon -1.6%.
- Criterion (ii) retained: B4 at-most-two-options share at L=8, alpha 0.10: Phi 0.031 (Belebele), 0.045 (XNLI v3); Falcon 0.000, 0.000 (all below 0.10). At L=2 Phi reaches 0.89 / 0.57, at L=4 0.094 / 0.132. Per-language calibration joint coverage at L=8: Phi 0.674 / 0.738, Falcon 0.552 / 0.595.
- Criterion (iii) NOT met: P1 does not beat the plug-in regression P4 in any of the 18 new cell-size combinations; A9 weakest-language predictor fails on Phi XNLI v3 (MAE above language-count-only at all sizes).
- Artifacts: a5_ablation.csv, a6_primary.csv, a7_grid.csv, a8_*.csv, a9_predictor.csv, a12_predictor.csv; logs artifacts/a13_cpu_run2.log.

## A14 (full baseline comparison on independent units; artifacts/tables/a14_baselines.csv, log artifacts/a14_run.log)
12 cells, L=8, alpha 0.10, 200 refit bootstraps. Relative size vs B4: B3 larger in 12/12 (median about +4.7%), B6 larger in 9/12 (median +5.3), B8 larger in 10/12 (median +7.2), CL smaller in 5/12, M2 smaller in 9/12 but no interval excludes zero (e.g. Qwen2.5-3B -15.2, CI -33.1 to +26.1; SmolLM3-3B Belebele +29.6), BS and B9 mixed. Pre-declared reading rule: one arm-cell pair counts as smaller (Granite XNLI v3, B9 -3.8%, CI -8.9 to -0.2, coverage 0.902); one cell-arm pair (M2 or BS or B3) indistinguishable; the rest inconclusive.

## A15 (usefulness criterion sensitivity; artifacts/tables/a15_criteria.csv, a15_summary.csv, log artifacts/a15_run.log)
14 cells, L=8, alpha 0.10, B4 vs PL. Medians (range) for B4: c1 (<=2 in every language) 0.01 (0 to 0.09); c2 (<=2 in >=6 of 8) 0.11 (0 to 0.38); c3 (every language pruned) 0.02 (0 to 0.22); c4 (mean share <=2) 0.26 (0.13 to 0.53); c5 (mean normalised pruning) 0.20 (0.10 to 0.52); c1 for pair bundles 0.39 (0.10 to 0.64). Pre-declared reading: c1, c2, c3 'rarely meets'; c4, c5, pairs no verdict. Llama Belebele c4 0.53, c5 0.52. Deviation: c2 undefined at L=2, pair row reports c1 only. Paper: Fig 1 redrawn without the temperature step; contributions restructured to joint coverage, equal-budget baselines, usefulness.

## A16 (role-assignment sensitivity; artifacts/tables/a16_roles.csv, a16_roles_raw.csv, log artifacts/a16_run.log)
100 random role re-assignments per cell, 14 cells, L=8. B4 mean coverage at alpha 0.10: 0.894 to 0.905 in every cell (individual assignments 0.795 to 0.965), so single-split deviations are draws from the spread. B9 vs B4 averaged over assignments: smaller in 13/14 cells at alpha 0.10 (median -2.1%, range -9.6 to +1.5), 10/14 at 0.05, 13/14 at 0.20, coverage within 0.01 of B4; BS within ~1% of B4 (median +0.9). B3 larger in 14/14. Descriptive: same item pools reused, not an independent test; pre-declared criteria A5/A6/A13 remain unmet. Paper updated (abstract, Results, appendix Table tab:a16).
