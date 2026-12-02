# Decision log
- 2026-12-02: repo scaffolded; papers fetched and title-checked (papers/extract_report.csv).
- 2026-12-02: no independent reviewer (ARIS/HKUSTDial/Codex) has been run on NOVELTY_DOSSIER.md. Statuses below are my own critical read and must not be presented as independent.

## Kill criteria
Stop the method claim if: (a) on real Belebele logits joint coverage under B2 stays within 3 pts of marginal coverage (no deterioration); (b) B4 total size is within 5% of the best oracle-scale diagnostic (nothing to gain); (c) M2 does not beat max(B6,B8) by >=5% on two model families in development. Then pivot to the multilingual diagnostic paper only if E1/E2/E8 are substantial.

## 2026-12-02 Phase 0 literature (reader-reported)
M2 incremental; write the dev objective; a Cleaveland-style baseline is needed before any real inference. Not independently reviewed yet.

## 2026-12-02 EB-v1 protocol frozen
M2 dev objective written down (docs/protocol_equalbudget_v1.md), sha256 prefix d70c514243631cc1, before any equal-budget run. Decision rule and 36-scenario grid pre-declared.

## 2026-12-02 EB-v1 primary result
M2: 1 win / 1 loss / 28 equivalent / 6 inconclusive vs the best valid normaliser at equal total budget (synthetic). Per the pre-declared rule, M2 earns no efficiency claim under this design. This does not touch the multilingual-diagnostic contribution (joint-coverage deterioration with L, per-language heterogeneity), which remains the more promising paper. Secondary sensitivities (N, dev fraction, alpha) and one post-hoc stronger-model run are in progress; their outcome carries no decision weight except to flag regimes where M2 might matter.

## 2026-12-02 EB-v1 secondary results
Pre-declared sensitivities: M2 is never worse than equivalent at N=800, loses in 6 of 36 scenarios at N=200 and 10 at dev 25% (dev-split cost is real, as the review warned). Post-hoc skill x1.5 run: M2 wins 17, loses 7, mean size 23.6 vs CL 24.8 and B4 25.1. Treated as a lead. **Next (pre-register before running):** EB-v2 = skill grid chosen to match accuracies measured on real models, N in {200, 400, 800}, same win/loss rule, then real Belebele/XNLI logits when a model is available (Phi-4-mini is cached; Belebele not yet downloaded).
