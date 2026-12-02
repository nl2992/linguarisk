# Scaling-Score Conformal Prediction for Multi-Target Regression (key: scaling_score_cp)

Rousseau and Messoudi. PMLR 329:1-31, 2026 (COPA, "Conformal and Probabilistic Prediction with Applications"), per the page header of the extracted text. No code link found in the extracted text.

**Read depth.** Read in full: abstract, Sections 1-6, Tables 1-4, Appendix A proof of Proposition 12 and Proposition 11 (the sandwich proofs), Appendix B dataset table. Skimmed: the remaining Appendix A proofs, Appendix C per-dataset figures (only the layout was checked). Not read: the linear-model and alpha=0.05 result figures.

## Problem and estimand
Multi-target regression, Y in R^d, fixed point predictor. Estimand is joint (simultaneous) coverage of all d components, P[Y in C(X)] >= 1-alpha (Sec. 3). Marginal over calibration and test draws, finite sample, assumption is exchangeability only (Sec. 3).

## Method
- Score (Def. 1, Eq. 1): sigma(e; b) = max_k e_k / b_k, the smallest dilation of a base vector b that contains the residual vector e. This is the same functional form as the max_l s_l / w_l score in LinguaRisk M2/B6.
- Base vector is not fixed in advance. It is the m'-th order statistic of the pooled calibration-plus-test residuals in each coordinate (Def. 2, Eq. 4), with m' = ceil(gamma (n+1)), so it is a clamp of the test residual to [L_k, U_k], the (m'-1)-th and m'-th calibration order statistics. All n+1 scores share the same base, which keeps exchangeability (Theorem 3, validity, proof in Appendix A).
- Because the base depends on the unknown test residual, the exact region R_alpha is implicit. The paper decomposes R^d_+ into 3^d cells (Def. 4, Props. 6-8) and proves R_alpha is downward closed (Prop. 9).
- Four nested outputs (Sec. 4.5, Prop. 12): inner box SCI (no validity guarantee), exact region, staircase SC2 (union of at most 2^d boxes, valid, Alg. 3, Prop. 11), outer box SCO (closed form, valid, Alg. 1, Prop. 10). SCO scores by max_k e_k/L_k and builds the box with U_k, so it is deliberately conservative.
- One hyperparameter gamma. Default gamma = 1-alpha (Sec. 4.6). Data-driven selection of gamma is listed as future work (Sec. 6).

## Guarantee type
Joint, marginal, finite sample. No conditional or group-conditional guarantee (listed as future work, Sec. 6). Assumes U_k > 0 (Props. 10, 11) and L_k > 0 for SCO.

## Dependence handling
None modelled. Dependence enters only through the max, so the joint quantile of the max score implicitly adapts to it. Positive dependence makes the max-based region tighter than Bonferroni, but the paper does not run Bonferroni.

## Efficiency optimisation
The scale vector comes from marginal calibration quantiles at level gamma, not from optimising volume. No dev split. All calibration data is used for both scale and quantile, which is the main contrast with the CHR baseline (splits calibration in two, Sec. 2.2) and with LinguaRisk M2 (scales from a disjoint development set).

## Experiments (Sec. 5)
- 29 real datasets, d in {2,3,4,6,8,12,14,16}, Appendix B Table 5. Random forest (100 trees). 60/15/25 train/calibration/test, 20 seeds, alpha in {0.05, 0.10}. Metrics: joint coverage, log10 volume.
- Baselines: Max, CHR (Sampson and Chan), TSCP (Fan and Sesia). Bonferroni is not a baseline.
- Table 2 (log10 volume, alpha=0.10), mean rank over seven methods: Max 5.66, CHR 4.24, TSCP 4.24, SCO 3.83, SC2 gamma=0.8 3.31, SC2 gamma=1-alpha 2.03, SC2 gamma_rect 4.69. SC2 gamma=1-alpha ranks first on 12 of 29 datasets (Sec. 5.2 text).
- Example per-dataset volumes (Table 2): Bio d=2 Max 6.08 vs SC2 4.01; House d=2 Max 11.17 vs SC2 5.22; SCM1d d=16 Max 44.28 vs SC2 43.87.
- Table 3: Pareto-pruned staircase fraction falls from 0.57 at d=2 (gamma=1-alpha) to below 0.001 at d >= 12.
- Table 4: calibration time at d=8, n=300: Max 0.034 ms, SCO 0.059 ms, SC2 2.77 ms, TSCP 4.65 ms.

## Limitations and things I could not square
1. Text says all methods are valid except SC2 gamma=0.8 on Births-2 (Sec. 5.2). Table 1 also shows SF2 (Solar Flare 2, d=3) at 0.872 (SCO), 0.868 and 0.870 (SC2 gamma=0.8 and gamma=1-alpha) and CHR 0.889 against a 0.90 target, and SF1 SC2 gamma=0.8 at 0.854. Mean over 20 seeds with n_test=268, so the shortfall is several standard errors. Either a tie or zero-residual degeneracy not discussed, or an implementation issue. This matters for any reproduction (B8) on bounded, tie-heavy scores.
2. "Advantage over Max grows with d" (abstract, Sec. 5.2) is not obvious from Table 2: at d=16 the SC2 vs Max gap in log10 volume is about 0.4 (SCM1d, SCM20d) while it is 2 to 6 on several d=2 datasets. The claim may refer to rank, not magnitude.
3. SC2 is exponential in d (2^d candidate boxes). Fine at L <= 16, relevant for MuBench-scale L=61.
4. Continuous residual assumption. Classification scores (1-p of true option) are bounded and tied. Not tested here.
5. Region is a union of boxes in residual space. For classification the LinguaRisk event is "true label in every per-language set", so SCO transfers directly (box) but SC2 changes the output object (a single set of candidate labels, not L sets).

## Overlap with LinguaRisk
High. Same score form and same joint-coverage target. Differences: base vector derived transductively from the same calibration set (no dev split), no efficiency objective beyond quantile level gamma, regression only, no languages. M2 cannot be called new on the max-of-scaled-scores construction. B8 is the right comparator for the "scale from calibration data" alternative to M2's "scale from dev data".
