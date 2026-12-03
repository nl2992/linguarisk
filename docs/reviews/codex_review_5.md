SCORE: 4

Weak reject for the ACL long-paper track. A8 strengthens the explanatory story, but the central findings remain an expected marginal-to-joint coverage gap, established remedies, and an efficiency refinement without a demonstrated independent-unit gain. Honest null results help credibility; they do not yet supply enough substance for eight pages.

**Strengths**

- Clear, relevant joint-coverage target, evaluated across four models and two benchmarks.
- Equal label budgets, cached inference, and unusually transparent reporting of clustering, post-hoc decisions, and failed confirmation.
- A5/A6 appropriately constrain B9’s claims without establishing that language-specific temperatures cannot help.
- A7/A8 reveal a stronger potential contribution: when multilingual joint sets become uninformative, and how language composition changes that boundary. Broader setting novelty remains **UNVERIFIED**.

**Top three fixes, ranked**

1. **Make independent-unit inference the paper’s primary evidence.** A5/A6 are already in an included table; the remaining problem is that the abstract, first results table, and conclusion still foreground repeated clustered-row results. Lead with independent-unit B4/BS/B9 coverage, size, paired uncertainty, and usefulness; add cached per-language and Bonferroni comparisons. Report coverage intervals and distinguish test-sample uncertainty from calibration-sample variation. Some apparent size gains accompany lower achieved coverage—for example, fresh-XNLI Qwen2.5-3B has B9 coverage 0.83 versus B4’s 0.89—so size alone cannot establish efficiency. Move the row-level grid and method inventory to the appendix. **CPU only.**

2. **Turn A8’s descriptive correlations into a tested prediction of useful bundles.** The previous review’s subset-enumeration request is substantially addressed; repeating it adds little. Using cached independent units, fit a simple development-only predictor of bundle usefulness from weakest-language accuracy and score dependence; assess it on held-out passages with calibration kept separate. Compare against language count alone and weakest-language accuracy alone. Bootstrap items jointly across subsets: 70 overlapping subsets are not 70 independent observations. Show prediction error and failures, alongside coverage and usefulness distributions. This would test whether composition offers actionable information beyond a partly mechanical correlation. **CPU only; exploratory on existing data.**

3. **Test whether B9 addresses score choice or unstable temperature estimation.** On cached Belebele logits, compare the current probability score with an APS score, each using plain joint calibration and per-language temperatures; retain shared temperature as a control. Freeze the small comparison grid, preserve independent development/calibration/test units and equal budgets, and refit the whole procedure in paired bootstrap draws. Report temperature variability, coverage, and absolute options removed. A score-dependent gain or a null would both sharpen the explanation. Respect A6’s XNLI stop rule. **CPU only; no downloads or new inference.**

The strongest route to a higher score is a validated account of useful language bundles and calibration limits. B9 can remain a carefully bounded hypothesis.