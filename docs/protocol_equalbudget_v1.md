# Protocol EB-v1: equal-total-budget comparison of joint conformal methods (SYNTHETIC)
Frozen before running. Purpose: test whether M2 (development-optimised scales) earns anything over strong normalisation baselines when it must pay for its dev split. Synthetic only; real-logit confirmation is a later, separate step. Purely CPU; no LLM calls.

## Setting
One semantic item has L language variants and K = 4 options. Per-language nonconformity s_l = 1 - p_l(true option). Language-l set = {option y : 1 - p_y <= q_l}. Simultaneous event = true option inside every language's set. Exchangeable unit = semantic item. Alpha = 0.10 (primary), 0.05 (secondary).

## Total labelled budget
Each replicate draws N = 400 labelled items (primary; 200 and 800 secondary) plus a fresh test set of 2,000 items.
- Methods without a dev stage use all N for calibration: B3, B4, B8-SCO.
- Methods with a dev stage split N into dev (50%, primary; 25% secondary) and calibration (rest): B6, CL, M2.

## Methods
- **B3** Bonferroni: per-language conformal at alpha/L.
- **B4** max-score, unit scales.
- **B6** dev-normalised max-score: w_l = 0.9-quantile of dev scores for language l; joint threshold on calibration.
- **B8-SCO** scaling-score outer rectangle (Rousseau and Messoudi 2026, Alg. 1, adapted): m' = clip(ceil(gamma(n+1)), 2, n), gamma = 1 - alpha; L_k, U_k = (m'-1)-th and m'-th order statistics of calibration scores in language k (L_k floored at 1e-6); sigma_i = max_k s_ik / L_k; lambda = ceil((1-alpha)(n+1))-th order statistic of sigma (infinite -> q_k = 1); q_k = lambda * U_k. Adapted: the paper assumes continuous residuals; scores here are bounded. SC2 is not implemented (2^L). Coverage is checked empirically, not assumed.
- **CL** Cleaveland-style (AAAI 2024, arXiv 2304.01075, read via a summariser, Sections 4-5 not read directly): on dev, find weights a on the simplex minimising the empirical (1-alpha)-quantile of max_l a_l s_l (softmax parameterisation, Nelder-Mead, 5 restarts incl. uniform start); scales w_l = 1/a_l; joint threshold on calibration. Adapted from trajectory regression to softmax scores.
- **M2 (written down now)** dev-optimised scale vector: choose w (mean-normalised to 1) by coordinate search over a grid of 28 values in [0.3, 3.0], 3 sweeps, to minimise the **dev mean total set size** at the dev's own in-sample joint threshold (c = ceil((n_dev+1)(1-alpha))-th order statistic of max_l s_l/w_l over dev); then joint threshold on the independent calibration items with that fixed w. Validity: exact joint coverage >= 1 - alpha for any fixed w (rank argument over calibration items). The dev objective is optimistic in-sample; this does not affect validity.

## Scenarios (36)
L in {4, 8, 16} x dependence rho in {0, 0.5, 0.9} (shared item-difficulty latent) x profile in {homogeneous (skill 1.5, noise 1), spread-skill (skill linspace 2.0 to 0.2, noise 1), spread-noise (skill 1.2, per-language noise sd linspace 0.6 to 1.8), mixed (spread skill and spread noise, reversed order)}. 100 replicates each, seed = replicate index. Same data for all methods within a replicate (paired).

## Endpoints
Primary: mean total set size (sum over languages of set cardinality, averaged over test items) at joint coverage >= 1 - alpha - 0.01 (validity gate: a method with mean joint coverage below that in a scenario is reported but excluded from "best comparator").
Secondary: joint coverage, worst-language coverage, empty-set rate.
Uncertainty: percentile bootstrap over the 100 independent replicates (10,000 resamples) for paired relative differences.

## Pre-declared decision rule (N = 400, dev = 50%, alpha = 0.10)
For each scenario compare M2 with the best valid comparator among {B6, B8-SCO, CL} (best by mean size in that scenario, chosen post hoc: this makes the test conservative against M2).
- M2 **wins** a scenario if its relative size reduction >= 3% with a bootstrap 95% CI lower bound > 0.
- M2 is **equivalent** if the whole 95% CI lies within +/-3%.
- M2 **loses** if its relative size increase >= 3% with CI lower bound > 0.
Across the 36 scenarios: report counts. **M2 earns a (conditional, synthetic) efficiency claim** only if it wins in >= 12 of 36 scenarios and loses in <= 6, including at least one scenario at L = 16. If it wins in < 6 or loses in > 12, treat M2 as not distinguished from or worse than the normalisers under this design and move the paper's weight to the multilingual diagnostic. Anything in between: inconclusive, run the budget and dev-fraction sensitivity before concluding. Sensitivity (secondary, no decision weight): N = 200 and 800, dev = 25%, alpha = 0.05.

## Limits to state
Synthetic generator; softmax score structure and tail shapes are our construction; K = 4; scenario grid is not data-derived; CL and B8 are adaptations; set-size objective treats all languages equally; real Belebele logits may differ.
