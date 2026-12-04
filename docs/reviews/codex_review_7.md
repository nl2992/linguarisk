SCORE: 4

Strengths

- Clear empirical warning: marginal calibration substantially misses simultaneous coverage across translations, while plain max-score largely restores it.
- Equal labelled budgets, cached inference, passage/premise grouping, independent-unit checks, and untouched XNLI confirmation are valuable design choices.
- The manuscript reports adverse evidence candidly: temperature gains remain unconfirmed; A12’s stronger comparator defeats the weakest-language predictor’s specificity.
- A11’s December 3 pre-declaration commit supports the dating clarification. The failed Falcon run and changed Holm family are disclosed.

Top 3 fixes, ranked

1. **Establish a substantial long-track contribution.** Joint max-score already appears in [PASC](https://arxiv.org/abs/2605.18812), and learned joint calibration has precedent in [Cleaveland et al.](https://arxiv.org/abs/2304.01075). Marginal coverage failing to imply joint coverage is expected. The translation-specific evaluation is potentially useful, but broader novelty remains **UNVERIFIED**. With B9 unconfirmed and A12 favouring the development plug-in, the surviving contribution is a narrow diagnostic study. Demonstrate a consequential multilingual use case or a robust, actionable finding beyond this expected failure, ideally where model competence permits informative sets.

2. **Make independent-unit evidence the primary analysis.** The prominent coverage table and “9 of 11” result still foreground clustered rows and repeated partitions of fixed pools. Those repetitions cannot establish population precision. Promote A5/A6/A11, include coverage uncertainty alongside efficiency, and distinguish inconclusive reductions from evidence of equivalence. Single-split coverage reaching 0.83 also warrants more prominence. Specify the finite-sample quantile and baseline adaptations mathematically; the appendix currently supplies tables without enough methodological detail to assess their fidelity.

3. **Reconcile the audit trail and provide an executable reproduction path.** `docs/results.md` opens with “Only smoke results exist” and retains superseded confirmation language. `scripts/reproduce.py` is a placeholder. Preserve historical entries but clearly identify current verdicts, canonical artifacts, and deviations—including A11’s Holm family. Clarify that A12’s P4 is a fitted regression using the development plug-in feature, rather than simply the raw plug-in estimate. These issues weaken reproducibility despite substantial disclosure.