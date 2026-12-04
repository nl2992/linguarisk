SCORE: 6

Strengths

- A legitimate, modest empirical contribution: the equal-budget comparison and language-bundle usefulness analysis add evidence beyond the predictable marginal-to-joint coverage gap.
- A14 materially strengthens soundness by comparing all baselines on independent units. The reported 12/12, 9/12 and 10/12 larger-set counts match the CSVs; learned-scale improvements remain inconclusive.
- The negative findings deserve credit: untouched XNLI confirmation fails, the weakest-language predictor loses to the plug-in regression, and the strongest temperature reduction accompanies lower coverage. These are useful results, honestly presented.
- Novelty is appropriately scoped. Joint max-score is established in [PASC](https://arxiv.org/html/2605.18812v1), and learned coordinate scaling predates this study in [Cleaveland et al.](https://arxiv.org/html/2304.01075v5). The contribution is the multilingual evaluation, not new conformal machinery.
- The audit trail documents consequential repairs and protocol deviations. The supplement’s package imports are repaired on inspection; the earlier import defect should not remain a criticism.

Top 3 fixes, ranked

1. **Sharpen the empirical payoff.** Make the usefulness boundary and equal-budget findings the central contribution throughout, including Figure 1 and the contribution list. The “at most two options in every language” criterion needs stronger justification or sensitivity analysis. One concrete multilingual review task, or a demonstrably informative model regime, would establish why these measurements change a practical decision. A new method is unnecessary.

2. **Make independent-unit uncertainty authoritative throughout.** Move the clustered-row temperature narrative into secondary analysis. Show coverage uncertainty alongside size differences in the main baseline comparison, especially where apparent reductions accompany undercoverage. A14 supports “no demonstrated improvement over B4,” not equivalence or optimality; its wide intervals leave meaningful gains unresolved. Distinguish conditional split averages from population coverage claims.

3. **Complete the methodological and reproduction contract.** State the finite-sample quantile explicitly and document baseline objectives and optimisers: CL uses a Nelder–Mead surrogate adaptation, not the cited paper’s optimisation procedure. The supplement’s `reproduce.py` still omits `run_a14_baselines.py`, so it reads the committed headline CSV without regenerating it; include that step and the decision log. Full clean-environment execution remains UNVERIFIED.

Overall, this is a credible, unusually candid empirical study with borderline long-track significance. The remaining concern is the depth and usefulness of its conclusions, not its failure to produce a winning method.