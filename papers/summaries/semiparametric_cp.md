# Semiparametric Conformal Prediction (key: semiparametric_cp)

Park and Cho. Manifest lists PMLR v258 (AISTATS 2025), park25c. The extracted text is a draft whose header reads "AISTATS 2024, Valencia ... Volume TBD", so the camera-ready may differ from what I read. UNVERIFIED: whether numbers in the camera-ready match.

**Read depth.** Read in full: abstract, Sections 1-8, Tables 1-2, Appendix 12-14 (split algorithm, Theorems 2, 3, 5 proofs, Table 3-4). Skimmed: Appendix 9-11 (vine and influence-function derivations), 15-17 (details, missing-at-random labels, Gaussian-density predictor, Table 5). Not read line by line.

## Problem and estimand
Multi-target regression with correlated residuals. Estimand: marginal joint coverage of the hyperrectangle Gamma = {y : |y_j - f_j(x)| <= Q_j for all j} (Definition 1, Eq. 6, Eq. 20).

## Method (Sec. 5, Algorithm 1)
1. Marginal ECDFs with an added +infinity point (Eq. 12), giving pseudo-observations U.
2. Fit a nonparametric vine copula (transformation local-likelihood kernel, pyvinecopulib, AIC for bandwidth and structure) to U (Sec. 5.1).
3. Plug-in quantile: the point on the level curve {C(u) >= 1-alpha} with smallest L1 norm in copula space, found with CMA-ES (Eqs. 15-17).
4. One-step correction with the efficient influence function (Eqs. 18-19), then map back through the inverse marginal ECDFs.
The selection of a single point on the level curve by minimum L1 norm is an efficiency choice, but it is made in copula (rank) space, not by volume or set size, and not on a separate split.

## Guarantees
- Theorem 2 (App. 13): asymptotically exact coverage, under absolute continuity and uniform consistency of the copula estimate. Sec. 5.3.
- Theorem 3: coverage >= 1-alpha-epsilon if sup|F* - F_hat| <= epsilon. The proof is brief and calls epsilon a "TV distance" while defining it as a sup-CDF distance. I regard the argument as informal.
- Theorem 5 (Algorithm 2, split version, App. 12): finite-sample validity "by the standard conformal argument" after a calibration split. The theorem text says Ical,1 is used for both marginals and copula while Algorithm 2 uses Ical,1 for marginals and Ical,2 for the copula, and the proof treats a vector threshold with a single rank. A vector-valued quantile is only a valid conformal threshold if the direction or shape is fixed independently of the ranking sample and the ranking is on a scalar. I could not confirm that this holds as written. This variant is the closest in spirit to LinguaRisk M2 (shape from one split, scalar quantile from a disjoint split), and the paper does not state it in that clean form.
So the headline method is only approximately valid. Authors say so in Limitations (Sec. 7).

## Dependence handling
Explicit: vine copula on marginal ranks. This is the main thing LinguaRisk's max-score does not do.

## Experiments (Sec. 6)
- Baselines: Independent (each target at level (1-alpha)^(1/d), which is a Sidak-type correction and is not distribution-free valid under arbitrary dependence), scalar L1/L2/Linf score, empirical copula (Messoudi et al.), plug-in vine, corrected vine. Table 3 (App. 14).
- Synthetic penicillin simulator d=3, n=96, 10 seeds (Table 1): Independent cov 0.96, eff 4.1; Scalar 0.93, 4.5; Empirical copula 0.93, 3.7; Plug-in 0.91, 3.7; Corrected 0.90, 3.5 (log volume, lower better). Table 4, n=200: Corrected 0.90, 3.6; Linf scalar 0.92, 4.0.
- Real data (Table 2, 5 seeds): Stock d=6 n=63, Caco2+ d=6 n=137, rf1/rf2 d=8 n=225, scm1d/scm20d d=16 n=448. Corrected coverage 0.90, 0.93, 0.91, 0.91, 0.91, 0.90; efficiency e.g. rf1 25.1 vs Independent 29.2 vs Scalar 27.7. Empirical copula undercovers badly (0.42 on rf1/rf2, 0.50 on Stock).
- Anomaly: in Table 2 the Independent, Scalar and Empirical-copula rows for rf1 and rf2 are numerically identical, and likewise for scm1d and scm20d. Possible copy artifact or genuinely identical baselines. Cannot verify.
- Small samples: Independent gives infinite sets on Stock where n=63 (Sec. 6.2).

## Limitations stated
Approximate validity only; CMA-ES is slow and gradient-free (Sec. 7).

## Reproducibility (B7)
Algorithm 1 and Eqs. 12-19 are given. Not specified in the text I have: CMA-ES settings (population, sigma, iterations), Monte Carlo sample size for the pairwise CDF integration, vine truncation level, family set, TLL bandwidth grid, tie handling, and how to treat bounded discrete scores. No code link in the text. So an adapted reimplementation is feasible, an exact reproduction is not claimed.

## Overlap with LinguaRisk
Medium. Same estimand family (joint coverage of an L-vector of scores, rectangular region), different mechanism (dependence modelling, asymptotic). Not a threat to the "finite-sample, split-based scaling" claim, but it is the right "dependence-aware" comparator and the paper's split Algorithm 2 shows the split-then-conformalise structure is already in the literature.
