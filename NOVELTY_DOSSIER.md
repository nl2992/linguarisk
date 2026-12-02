# Novelty dossier (LinguaRisk (Paper 8))
**Provisional, self-assessed, not independently reviewed.**

Max-score joint conformal is established machinery (B4). Scaling-score and semiparametric CP (both fetched, unread in depth) are the closest competitors; a dev-optimised scale vector (M2) is likely **incremental**. Candidate surviving contributions: (i) the multilingual diagnostic (marginal-to-joint deterioration with L, E1/E2), (ii) efficiency-at-matched-joint-coverage of M2 vs B6/B8, (iii) honest unseen-language evaluation. Status: *Unverified* until papers/summaries compare against Park et al. 2025 and Rousseau et al. 2026 formally.

Classification vocabulary: Established / Incremental / Potentially novel / Directly contradicted / Unverified. Nothing here is yet classified as Potentially novel with evidence; do not claim absence of prior work from the failure of an initial search.

## Phase 0 literature outcome (2026-12-02; reader-reported, not independently reviewed; see docs/literature_review.md and papers/summaries/)
- **M2 is incremental as stated; novelty risk high.** Closest: Cleaveland et al., AAAI 2024 (arXiv 2304.01075): scores a case by a max over coordinates of scaled errors, fits the scales on one calibration split by minimising the empirical quantile of that max, then takes the conformal quantile on a disjoint split, with a joint finite-sample guarantee. Swapping 'time step' for 'language' gives M2. The reader saw it only through an HTML summariser: Sections 4-5 and Appendix D need a direct read.
- Scaling-score CP (B8) uses the same score form max_k e_k/b_k with scales from calibration order statistics (no dev split). Fan and Sesia (transductive standardisation) and CHR: abstract level only.
- No multilingual simultaneous-coverage precedent found (not proof of absence). Per-language thresholds exist (arXiv 2609.37861, venue UNVERIFIED; Zerva and Martins, TACL 2024). PASC (arXiv 2605.18812) reportedly makes 'max-score for NLP' established.
- **Dev-split cost risk:** B6, scaling-score and TSCP use all n items for scales and quantile; M2 pays a dev split. With about 900 Belebele questions (488 passages) the cost can cancel the gain. Belebele has two questions per passage: split by passage.
- B8 is reproducible from the text (SCO Alg. 1, SC2 Alg. 3; SC2 costs 2^L). B7 is adaptable but not reproducible (no CMA-ES settings, MC size, vine choices or code link; the extracted text is a 2024 draft).
- M2's dev objective is not written down in our docs, and every efficiency comparison depends on it. **Action: write it.**
- Surviving candidate: the multilingual diagnostic (joint-coverage deterioration with L, per-language heterogeneity) and honest unseen-language evaluation, both result-dependent.
- Gate before any real inference: implement a Cleaveland-style learned-scale baseline and B8; compare at equal total labelled budget on synthetic and then real logits, split by passage, equivalence margin on set size pre-registered.
