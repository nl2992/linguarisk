# LinguaRisk paper outline (draft, 2026-12-03). Claim-evidence map; no prose yet.
Working title: Joint conformal prediction sets across translations: coverage failure of per-language calibration and a simple fix.
Target: ACL 2027 Main (Findings is the realistic fallback; see NOVELTY_DOSSIER.md neighbour check).

## Setting
One item has L translations; the model returns option probabilities in each language; the target is simultaneous coverage: the true option lies in every language's set with probability >= 1 - alpha. Exchangeable unit = semantic item; split unit = passage / premise.

## Claims, evidence, limits
| # | Claim | Evidence (file) | Status | Limits |
|---|---|---|---|---|
| C1 | Per-language (marginal) calibration breaks joint coverage as L grows: 0.90 -> 0.59-0.71 at L=8 | docs/results.md; artifacts/tables/fig2_coverage_curves.csv; Fig. 2a; 3 Qwen models x Belebele, XNLI | Supported (8 cells incl. SmolLM3) | Qwen and SmolLM3 only; the dependence across languages is those models'; per-language-coverage gap itself is known (2610.37688, 2611.01370) |
| C2 | Plain max-score over translations holds joint coverage (0.899-0.905) in every cell | same; EB-v2 raw tables | Supported | rows within a passage are not independent; checked empirically only |
| C3 | Learned-scale methods (dev-normalised, SCO, Cleaveland-style adaptations) usually do not beat plain max-score on real logits | EB-v2/EB-v3 tables | Supported as a descriptive finding | CL and SCO are our adaptations, read through a summariser for CL |
| C4 | Per-language temperature fitted on the dev half, then plain max-score on calibration (B9), gives smaller sets at equal budget: Belebele 3.7-8.5% below max-score (3/3 models), fresh XNLI 2.9-3.5% below (2/3), 1.5B 1.5% above | docs/results.md A2, A3; scripts/analyse_a3.py | Post-hoc recipe, confirmed on fresh XNLI items under pre-declared rule | small effects on XNLI; Qwen only; one prompt per benchmark; CIs over the same premises |
| C5 | M2 (dev-optimised scales) is not needed once temperature is handled | A1/A2 | Supported for these models | M2's objective and search were ours |
| C6 | Synthetic: M2 not distinguished at base strength; regime-dependent | EB-v1 | Supported (synthetic) | synthetic generator is our construction |

## Not claimed
SOTA; novelty of temperature scaling or of per-language thresholds; transfer to non-Qwen models (pending SmolLM3); transfer to generation tasks; any finite-sample guarantee beyond the standard exchangeability argument for fixed scales (B9 fits T on a separate dev half, so validity for fixed T holds by the same rank argument).

## Sections
1 Intro (Fig. 1) | 2 Related work (per-language CP, joint CP with learned scales: Cleaveland et al., Rousseau and Messoudi; XDecideBench; temperature scaling) | 3 Setting and methods (B1-B9, M2 in appendix) | 4 Experiments: logits, benchmarks, protocol, equal budget | 5 Results (C1-C4; Fig. 2; table) | 6 Limits | Appendix: synthetic EB-v1, protocols, ledger, reproducibility.

## Open before drafting prose
Non-Qwen check done (SmolLM3, A4: transfers, effects 0.4-2.3%); more families if possible; full reads of 2610.37688 and 2611.01370; direct database searches; decide whether application framing (translation-consistency check) is needed; humanizer pass on prose; reviewer pass (Codex 6.1, medium).
