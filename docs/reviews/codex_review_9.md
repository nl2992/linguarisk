SCORE: 5

Strengths

- A credible, useful empirical study: per-language calibration reaches only 0.51–0.74 joint coverage across eight translations, while plain joint calibration is a strong equal-budget baseline.
- The negative findings deserve credit. Independent-unit tests leave B9 unconfirmed; A12 defeats the weakest-language predictor’s specificity; A13 reveals further failures. The manuscript reports these outcomes instead of manufacturing a method success.
- The audit trail documents consequential corrections: passage-level separation, uncertainty limitations, multiplicity deviations, quantisation and unsuccessful model additions. Cached logits and independent-unit analyses substantially strengthen confidence.
- Novelty is appropriately modest. Joint max-score construction is established in [PASC](https://arxiv.org/abs/2605.18812), with learned joint scaling preceding this study in [Cleaveland et al.](https://arxiv.org/abs/2304.01075). The contribution is the multilingual comparison and its empirical lessons; broader priority remains UNVERIFIED.

Top 3 fixes, ranked

1. **Make the surviving empirical contribution the paper’s centre.** The introduction, schematic and conclusion still give B9 disproportionate attention despite failed confirmation. Lead with equal-budget baseline performance, language-composition effects and the coverage–informativeness trade-off. Explain a concrete application requiring coverage in every translation and justify “at most two options everywhere” as its utility criterion. Honest negative results can support acceptance, but the current practical payoff remains underdeveloped.

2. **Align the principal comparisons with independent-unit inference.** The full B3/B6/B8/CL/M2 comparison still rests on clustered row-level analyses; independent-unit checks mainly evaluate temperatures. Extend that comparison with passage/premise-level uncertainty and report coverage beside size. Distinguish failure to establish improvement from equivalence. Phi’s 13.8% reduction with coverage falling from 0.882 to 0.816 especially cannot establish improved efficiency at matched coverage. Document the adaptations sufficiently to bound conclusions about the original methods.

3. **Repair the submitted reproduction package.** Static inspection finds supplement scripts importing `project.methods` and `project.data`, whereas the archive contains `src/linguarisk`, with no corresponding `project` package. The archive also lacks a dependency manifest and reproduction README. Correct the imports and verify a clean extraction through table regeneration. Execution was UNVERIFIED here.

Overall: borderline reject for ACL long track. The empirical evidence has value; the remaining gap is a sharper, fully supported contribution and a working submission artifact, rather than a requirement for a positive temperature result.