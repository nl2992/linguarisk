SCORE: 6

Strengths

- A credible, modest empirical contribution: eight models, 14 independent-unit cells, equal-labelled-budget comparisons, and useful evidence about the cost of simultaneous coverage across translations. An honest negative study can merit ACL acceptance.
- The paper correctly credits established joint conformal machinery. Its contribution is the multilingual evaluation, rather than methodological novelty; [PASC](https://arxiv.org/abs/2605.18812) already uses joint maximum-score calibration.
- A15 materially improves the usefulness claim: sets seldom become short **in every language**, while average pruning remains meaningful. Including Llama-3.1-8B NF4 strengthens this scoped conclusion.
- A16 addresses the marginal-versus-conditional coverage concern. Near-target average B4 coverage and small descriptive B9 reductions are informative; retaining the failed confirmation verdicts is appropriate.
- The audit trail earns credit: the passage-split bug, misleading earlier uncertainty estimates, stronger predictor baselines, and unsuccessful confirmation attempts are disclosed. The supplement includes cached logits and analysis scripts.

Top 3 fixes, ranked

1. **Sharpen the empirical insight and practical significance.** Marginal coverage failing to imply simultaneous coverage is expected, and max-score calibration is established. The strongest contribution is the measured coverage–pruning–bundle-composition trade-off. Organise the paper around that result and explain a concrete decision it informs. A15 supports “rarely short everywhere,” not broadly “uninformative”; the Llama pruning results make that distinction consequential. Translation-specific novelty beyond the examined literature remains **UNVERIFIED**.

2. **Make comparison claims consistently coverage-aware and implementation-specific.** Bonferroni’s larger sets also buy higher observed coverage; size alone does not establish inferior efficiency. Present coverage and size together, with matched-coverage comparisons where feasible. Limit conclusions about CL/B8 to the implemented adaptations, especially because CL replaces the source optimisation procedure. A16 supports a promising B9 hypothesis, but neither establishes a population gain nor proves that every earlier coverage penalty was solely a split artifact.

3. **Consolidate the statistical account and correct remaining inconsistencies.** Clearly distinguish the historical clustered-row grid from the primary independent-unit analyses, including Belebele’s 200 versus XNLI’s 400 labelled items. Correct the A16 assignment range: the raw B4 records at α=0.10 span approximately **0.795–0.965**; the appendix generator instead reports extrema of per-cell percentile bounds as the assignment range. Reconcile the Holm-family chronology and label superseded claims in `docs/results.md`. These are repairable reporting issues, but they currently weaken an otherwise unusually transparent audit.

My assessment is borderline positive: sufficient substance for consideration as a careful empirical paper, but below clear accept for the long track.