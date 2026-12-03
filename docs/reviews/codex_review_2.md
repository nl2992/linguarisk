SCORE: 4

Weak reject. The multilingual evaluation is worthwhile, but the efficiency claim remains uncertain. A5 improves the paper’s credibility by testing the right objection; its failed criterion does not establish that B9 is ineffective.

**Strengths**

- Clear simultaneous-coverage target, with a substantial empirical gap between per-language and joint coverage.
- Fair total label budgets, cached inference, multiple models and benchmarks, and unusually candid disclosure of post-hoc development.
- A5 directly tests language-specific versus shared temperature using independent units and refitted bootstrap estimates.
- Plain max-score being difficult to beat could support a useful empirical paper. Method novelty is incremental; broader novelty remains **UNVERIFIED**.

**Three fixes, ranked by likely score impact**

1. **Make independent-unit evidence the main result, including coverage uncertainty.** The headline tables still privilege clustered-row averages, while A5 is relegated to a paragraph. Replace or accompany them with B4/BS/B9 sizes, paired intervals, and coverage intervals from A5. The linked CSV shows Belebele B9 coverage of 0.875 for Qwen3 and 0.826 for SmolLM3; these observations require discussion, though they alone do not refute marginal conformal validity. Remove “hold it” from the coverage caption and “restores it” from the conclusion. Use cached logits, CPU only; never choose thresholds from test coverage.

2. **Run one adequately sized, untouched confirmation instead of accumulating split seeds.** Freeze two existing models—Qwen3-1.7B and SmolLM3-3B—and sample 800 previously unused XNLI premises, one label-blind hypothesis each. Allocate 400 labelled units and 400 test units; compare B4 using all 400 calibration labels against BS/B9 using 200 development plus 200 calibration labels. Eight languages require **12,800 local scoring calls total**, with that hard cap and ledger entries. Cache once; bootstrap independent units with refitting. Predeclare multiplicity handling and distinguish evidence of any reduction from evidence exceeding 3%. A null result should narrow the claim, not trigger another search.

3. **Demonstrate useful output reduction, not just percentage improvement.** “2.6 to 2.8 of 3 options” leaves operational value doubtful. From independent-unit caches, report absolute options removed, full-set frequency, and the fraction of items whose sets contain at most two options in every language, alongside joint coverage. Compare B4, BS, B9 and Bonferroni at a small, frozen grid of coverage targets; show uncertainty without selecting the best target afterward. CPU only. A credible usefulness boundary—or a clear negative result—would strengthen the contribution more than another scale optimizer.