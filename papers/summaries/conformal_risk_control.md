# Conformal Risk Control (key: conformal_risk_control)

Angelopoulos, Bates, Fisch, Lei, Schuster. arXiv 2208.02814v4 (June 2025 revision); published ICLR 2024 (per the SAFER reference list, which cites it as ICLR 2024).

**Read depth.** Shorter summary as agreed. Read: abstract, Section 1, Theorems 1-2, Propositions 1-5 statements, Section 4.3 (multiple risks). Not read: proofs, Section 3 experiments, Sections 4.4-4.5.

## What it guarantees
For exchangeable non-increasing bounded losses L_i(lambda), choosing lambda_hat = inf{lambda : (n/(n+1)) R_hat_n(lambda) + B/(n+1) <= alpha} gives E[L_{n+1}(lambda_hat)] <= alpha (Theorem 1, Eq. 3-5). Expectation-level, marginal, finite-sample. Lower bound alpha - 2B/(n+1) under continuity and i.i.d. (Theorem 2), so it is tight up to O(1/n). The miscoverage loss recovers split conformal (Sec. 1, Sec. 2.3).
- Monotonicity matters: without it, risk can be pushed to B - epsilon (Proposition 1). Corollary 1 handles non-monotone losses by taking the running supremum.
- Extensions: covariate shift (Prop. 2), non-exchangeable via total variation (Prop. 3), quantile risk (Prop. 4), multiple risks (Section 4.3, Eqs. 12-13, Prop. 5), adversarial, U-statistics.

## Relevance to LinguaRisk
1. Simultaneous coverage over L languages is a special case of "multiple risks" (Sec. 4.3): take the loss indexed by language, control sup_l E[L(lambda; l)]/alpha(l) <= 1 by lambda_hat = sup_l lambda_hat_l. That is a Bonferroni-free max-over-languages rule in the lambda domain and controls a worst-language expected risk, not the probability that all languages are covered simultaneously. Different estimand from charter estimand 3 (all-L joint coverage), same as estimand 4 (worst language). Keep them separate.
2. The all-L joint coverage guarantee in charter.md is an instance of Theorem 1 with a scalar indicator loss on max_l s_l/w_l <= lambda, for fixed w. M2's validity does not need anything beyond this and standard split conformal.
3. In-expectation vs PAC: CRC controls the mean over calibration draws. A conditional-on-calibration (high-probability) statement needs LTT-style or beta-quantile treatment (charter.md says not implemented).

Not multilingual; no dependence structure; efficiency not optimised by the method.
