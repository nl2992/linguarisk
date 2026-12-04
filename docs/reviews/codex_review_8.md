SCORE: 6

Strengths: A credible, carefully scoped empirical study with useful negative findings. The equal-budget comparisons show that plain joint max-score is difficult to improve upon, and the language-subset analysis adds practical information beyond the expected failure of marginal coverage to imply joint coverage. A method need not win for these findings to merit publication.

Novelty is modest but appropriately acknowledged: joint max-score already appears in [PASC](https://arxiv.org/abs/2605.18812), and learned joint scaling has [earlier precedents](https://arxiv.org/abs/2304.01075). The contribution is the multilingual evaluation and its empirical lessons. Priority beyond the dossier’s search scope remains UNVERIFIED.

A13 meaningfully strengthens family diversity and the narrow finding that eight-language sets remain rarely informative. It does **not** establish temperature scaling’s benefit: Phi’s −13.8% size change accompanies coverage falling from 0.882 to 0.816, and the shared-temperature comparison and Holm criterion fail. Phi’s XNLI predictor failure also usefully limits generalisation. NF4 disclosure is appropriate; evidence remains confined to small models.

The audit trail deserves substantial credit: cached inference, call caps, documented split corrections, untouched independent-unit confirmation, and explicit reporting of failed criteria. A12’s stronger baseline genuinely tests—and weakens—the proposed weakest-language explanation.

Top three fixes, ranked:

1. **Make independent-unit evidence the paper’s primary evidential structure.** The main coverage table and figure still foreground clustered-row re-partitions; their intervals describe split randomness, not population uncertainty. Promote independent-unit coverage and usefulness, extend the key equal-budget baseline comparisons to those units, and report size alongside coverage uncertainty. Preserve B9 as an unconfirmed hypothesis.

2. **Sharpen the empirical contribution and practical interpretation.** Lead with when joint sets help, how language composition changes usefulness, and why extra calibration complexity often fails. “At most two options in every language” is a demanding operational criterion; distinguish failure on that criterion from absence of any useful pruning. A13 broadens evidence, but neither model count nor an expected marginal-to-joint gap alone supplies long-track significance.

3. **Reconcile the submission artifacts with the final claims.** The checked `supplement_anon.zip` predates A12/A13 and contains a 38-byte `reproduce.py`; the repository’s current script is substantially different. The “Current verdicts” header still says Falcon was not scored, and the abstract’s seven-model coverage range ends at 0.71 despite Phi XNLI reaching 0.738. Refresh the supplement, summaries, and multiplicity-family accounting.

This is borderline for the long track: the honest empirical contribution warrants consideration, but the primary presentation and submitted reproducibility package still need consolidation.