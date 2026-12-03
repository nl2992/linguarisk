SCORE: 4

Weak reject for the ACL long-paper track. A7 improves the empirical story, but the paper still establishes an expected coverage failure and evaluates established remedies; its proposed refinement has no demonstrated independent-unit efficiency gain. The null results are valuable, but the explanatory contribution needs strengthening.

**Strengths**
- Clear joint-coverage target, with substantial marginal-to-joint deterioration across four models and two benchmarks.
- Equal label budgets, cached inference, and unusually candid reporting of post-hoc choices and uncertainty.
- A5/A6 meaningfully challenge B9. Their null results justify caution, not a conclusion that language-specific temperatures cannot help.
- A7 identifies a useful limitation: eight-language sets are largely uninformative. Broader setting novelty remains **UNVERIFIED**.

**Top three fixes, ranked**

1. **Make independent-unit evidence the headline evidence.** Promote A6 into a main table alongside A5, reporting B4/BS/B9 sizes, paired intervals, coverage intervals, and usefulness; add per-language and Bonferroni comparisons from caches. Scope the abstract’s “0.897–0.905 in every cell” explicitly to repeated clustered-row experiments: independent-unit B4 coverage includes 0.875 and approximately 0.83. Explain that single-split undercoverage does not itself refute marginal validity. For eight pages, move most method-code inventories and row-level results to the appendix. **CPU only.**

2. **Separate language count from language composition.** A7’s favorable small-\(L\) regimes use a fixed order starting with English; this cannot establish that small multilingual bundles generally produce useful sets. Using independent-unit caches, evaluate all 8 singleton, 28 pair, and 70 four-language subsets, plus the eight-language bundle. Report coverage and usefulness distributions across subsets, with item-level uncertainty; relate differences to development-estimated weakest-language accuracy and error dependence. Show every subset, without selecting winners on test data. This could turn A7 into a substantive explanation of when joint prediction is useful. **CPU only.**

3. **Test the temperature mechanism beyond one fixed shrinkage value.** A7’s BH result—within 0.7 total options of B9—does not establish whether shrinkage stabilizes estimation or merely changes little. On cached independent-unit Belebele data, compare B4, shared temperature, B9, and a small predeclared shrinkage grid; select shrinkage within development data, leave calibration separate, and refit the complete procedure in paired bootstrap draws. Report temperature instability and size differences alongside achieved coverage. Treat this as exploratory on previously examined data and respect A6’s XNLI stop rule. **CPU only; no additional model downloads.**

The strongest route upward is an explanatory empirical paper about useful language bundles and calibration limits. Another small row-level percentage improvement would add little.