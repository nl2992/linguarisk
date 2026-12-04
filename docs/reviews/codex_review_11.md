SCORE: 7

**Strengths**

- A credible, useful empirical study: eight models and 14 independent-unit cells establish substantial marginal-to-joint coverage deterioration and show how rarely eight-language sets narrow every language to two options. Llama-3.1-8B NF4 materially strengthens the scope.
- The negative findings deserve credit. B9 remains unconfirmed, apparent reductions sometimes accompany lower coverage, and the development plug-in outperforms the weakest-language proxy. These are informative outcomes, not failed contributions.
- A5/A6/A14 substantially improve soundness through independent units, refitted bootstraps, untouched premises, and equal labelled budgets. Cached logits and the supplement make the evidence inspectable; the archived A12/A14 CSVs match the workspace after newline normalization.
- Novelty is modest but appropriately empirical. Joint max-score is established in [PASC](https://arxiv.org/abs/2605.18812), and learned scaling has clear [precedent](https://arxiv.org/abs/2304.01075). The multilingual comparison and usefulness analysis provide the contribution. Priority beyond the dossier’s search remains **UNVERIFIED**.

**Top 3 fixes, ranked**

1. **Make the independent-unit study the paper’s main narrative and reconcile every claim.** The abstract still reports 12-cell baseline counts; the contributions mention only three later models; the appendix retains 12-cell coverage ranges. The 0.897–0.905 repeated-partition claim needs an explicit restriction to the original row-level grid. Lead with the 14-cell tables and move the historical B9 investigation behind them.

2. **Tighten statistical and baseline reporting.** Wide intervals support “no demonstrated improvement,” not equivalence or established superiority of B4. Put coverage and uncertainty beside size comparisons, and distinguish A14’s unadjusted descriptive star from Holm-controlled confirmation. Reconcile A13’s “two contrasts per new model” wording with the four-contrast family retained after Llama was added. Correct the appendix’s M2 description: the code uses coordinate-grid search, not CL’s Nelder–Mead optimiser. Claims about CL should remain explicitly about this adaptation.

3. **Explain the useful scientific lesson beyond the expected multiple-testing effect.** Foreground language composition, the directly estimated usefulness baseline, and where small bundles remain informative. The two-option criterion is defensible but restrictive: Llama’s Belebele sets still prune substantially despite rarely satisfying it across all eight languages. Present both measurements prominently and keep conclusions tied to these prompts, scores, benchmarks, and quantized checkpoints.

I lean accept for the empirical contribution and honest negative evidence. The remaining issues concern precision, interpretation, and presentation; they keep this below clear accept.