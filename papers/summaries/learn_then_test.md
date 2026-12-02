# Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control (key: learn_then_test)

Angelopoulos, Bates, Candes, Jordan, Lei. arXiv 2110.01052v5 (October 2022 version); Annals of Applied Statistics 2025 (per the SAFER reference list).

**Read depth.** Shorter summary as agreed. Read: abstract, Sections 1-1.2, Section 2.1 (procedure, Theorem 1), keyword-located statements of Props. 1-7 on FWER procedures, Section 4 passage on joint tuning, Appendix D (split fixed-sequence testing). Not read: experiments (Sec. 3-4), most proofs.

## What it guarantees
Define a risk R(T_lambda) over a (possibly multi-dimensional, non-monotone) parameter set. For each lambda_j in a finite grid test H_j: R(lambda_j) > alpha with a valid p-value, then return lambda-set Lambda_hat by a family-wise-error-rate-controlling procedure. Theorem 1: P(sup_{lambda in Lambda_hat} R(lambda) <= alpha) >= 1 - delta. So an (alpha, delta) risk-controlling predictor: high probability over the calibration sample, not an expectation (Def. 1, Sec. 1.1). Any member of Lambda_hat may be chosen data-adaptively (e.g. to maximise efficiency) with no double-dipping penalty (Sec. 2.1 remarks; Section 4 text preceding Appendix D, where the final lambda is chosen by optimisation after FWER control).
- p-values from Hoeffding-Bentkus (Prop. 1), Bonferroni (Prop. 2), fixed-sequence testing (Prop. 3), sequential graphical testing (Prop. 5).
- Appendix D, split fixed-sequence testing: learn the testing path on one split, run the fixed-sequence test on a disjoint split, "learn the graph from an extra data split" while keeping FWER control.

## Relevance to LinguaRisk
1. The M2 pattern, "choose the multi-dimensional scale vector w on a dev split, then certify on disjoint data", is the same structural idea as split fixed-sequence testing (App. D) and as LTT's remark that after FWER control the practitioner may pick the efficiency-optimal lambda. M2's validity claim in charter.md is therefore not novel as a proof device; it is the standard LTT/split-conformal argument.
2. The all-L event is a conjunction of L per-language events at a single parameter lambda; LTT gives the high-probability (PAC) version, which would be the principled way to close the "conditional-on-calibration" gap noted in charter.md.
3. LTT is parameter-search on a grid. With L up to 61, a grid over w is infeasible; M2 uses a low-dimensional or learned w, so the combinatorics differ.
Not multilingual; efficiency is secondary.
