SCORE: 7

Strengths

- A credible, useful empirical study: eight models and 14 independent-unit cells establish the substantial marginal-to-joint coverage gap and quantify the cost of simultaneous coverage across translations. This merits credit without a new algorithm.
- The strongest contribution is the usefulness map: language composition matters, eight-language sets seldom become short everywhere, yet average pruning remains meaningful. A15 appropriately qualifies this conclusion across alternative criteria.
- The audit trail increases confidence. Independent-unit checks replace optimistic row-level inference; unsuccessful temperature confirmation and the stronger plug-in predictor are reported honestly. NF4 models, labelled budgets, baseline adaptations and protocol deviations are disclosed.
- A16 usefully separates split variability from average coverage. The raw B4 range is correctly 0.79514–0.96528; cell means are 0.89354–0.90469. Repeated assignments provide descriptive robustness, not additional independent evidence.
- Novelty is modest but reasonably scoped: joint maximum-score calibration already appears in [PASC](https://arxiv.org/abs/2605.18812), and learned joint scaling has precedent in [Cleaveland et al.](https://arxiv.org/abs/2304.01075). The multilingual evaluation and negative findings carry the contribution. Priority beyond the searched literature remains UNVERIFIED.

Top 3 fixes, ranked

1. **Make the empirical insight the paper’s organizing argument.** Lead with the coverage–pruning–bundle-composition trade-off and the practical value of estimating usefulness directly on development data. Compress the temperature chronology further. The present manuscript still devotes disproportionate attention to an unconfirmed refinement, obscuring why the measurement study warrants a long paper.

2. **Make comparative efficiency assessable at comparable coverage.** “Bonferroni buys coverage” is the correct correction, but nominal-alpha size comparisons cannot establish efficiency superiority. Present coverage–size trade-offs across the existing alpha grid, clearly distinguishing adapted baselines from source algorithms. Retain “no demonstrated improvement”; avoid implying dominance or equivalence from wide intervals.

3. **Resolve the remaining statistical and textual inconsistencies.** The contribution list says only Granite’s interval excludes zero, whereas Phi’s B9 interval also does; its coverage penalty and failed adjusted criterion are the relevant qualifications. Remove the categorical statement that earlier coverage penalties are therefore split-specific, which the next sentences correctly qualify. Explicitly distinguish the clustered row-level protocol from the primary independent-unit protocol.

I lean accept for the substantive, candid empirical contribution. Limited application validation, unequal realised coverage and a diffuse presentation keep this below clear accept.