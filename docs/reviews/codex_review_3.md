SCORE: 4

Weak reject. A6 answers the previous review’s main experimental request and returns a null result. That improves credibility, but leaves a modest empirical contribution: an established joint procedure works, while the proposed refinement has uncertain efficiency gains.

**Strengths**

- Clear simultaneous-coverage target; the marginal-to-joint deterioration is substantial and consistent across four models and two benchmarks.
- Fair label budgets, cached inference, and candid disclosure of post-hoc development and statistical limitations.
- A5 and A6 test substantive objections. Neither establishes that B9 is ineffective; neither supports a reliable improvement.
- The finding that plain max-score is difficult to beat could support a useful empirical paper. B9 is incremental; broader novelty remains **UNVERIFIED**.

**Top three fixes, ranked**

1. **Make independent-unit evidence the paper’s backbone.** Put A6’s B4/BS/B9 sizes, paired uncertainty, coverage intervals and usefulness metrics in the main table, alongside A5. Include per-language calibration and Bonferroni on those same independent units. Demote clustered-row averages to supporting evidence. Explicitly discuss A6’s 0.875 B4 coverage and A5’s approximately 0.83 cells without treating single-split deviations as proof of invalidity. All computation uses cached logits on CPU.

2. **Test a precise explanation for when language-specific temperatures help.** On cached Belebele logits, freeze an exploratory comparison of B4, shared-temperature BS, B9 and temperatures shrunk toward a shared value. Use one question per passage; choose shrinkage using development data only. Report temperature stability and paired set-size uncertainty with refitting. A5’s consistently negative Belebele point estimates justify this bounded test despite wide intervals. Treat it as exploratory; respect A6’s stop rule for further XNLI searching.

3. **Establish whether joint calibration buys useful decisions anywhere.** Extend A6’s usefulness analysis to independent-unit Belebele caches: options removed, full-set frequency, and fraction with at most two options in every language, comparing per-language calibration, Bonferroni, B4, BS and B9. Report these against achieved joint coverage over one fixed grid of language counts and coverage targets, showing every cell. This CPU-only analysis should identify a credible operating regime—or establish that these models mostly require full sets. Either outcome is more valuable than another small percentage win.

The route upward is a statistically sound account of when joint sets help and when they become vacuous. More split seeds or another XNLI confirmation would not resolve the current contribution gap.