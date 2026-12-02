# Conformal Prediction for Natural Language Processing: A Survey (key: cp_for_nlp)

Campos, Farinhas, Zerva, Figueiredo, Martins. TACL vol. 12, pp. 1497-1516, 2024 (published November 2024).

**Read depth.** Read: abstract, Sections 1-4 (definitions, guarantees, conditional CP, non-exchangeability, CRC, other variants), the start of Section 5 (text classification, tagging), Section 6 (future directions and open challenges). Skimmed by search: the rest of Section 5 (NLG, MT, QA applications). Not read: references.

## Content
- Split CP and the exchangeability guarantee: Theorem 1, 1-alpha <= P[Y in C] <= 1-alpha + 1/(n+1) (Sec. 3.1).
- Conditional coverage is not achievable in general (Sec. 4.1); Mondrian CP gives group-conditional coverage by computing group-specific quantiles (Sec. 4.1, Eq. 4), cited for class imbalance and fairness.
- Beyond exchangeability: Barber et al. total-variation bound, Eq. 5 (Sec. 4.2).
- Conformal risk control and LTT (Sec. 4.3, Eqs. 6-7).
- Future directions (Sec. 6): HCI, label variation, fairness (equalised coverage across groups, Sec. 6.3), data limitations, evaluation, open challenges at sentence and token level and distribution shift.

## Multilingual coverage
A case-insensitive search of the extracted text for "multilingual", "cross-lingual", "language-specific" and "languages" returns no match. The survey therefore does not discuss language as a conditioning variable or a joint-coverage axis. That is a statement about the extracted text only. I did not read Section 5 fully, so a passing mention in the NLG or MT subsections could exist.

## Multi-output coverage
Not discussed as simultaneous coverage. Section 6.2 mentions that multiple outputs can be correct (label variation), a different notion.

## Guarantee type, dependence, efficiency
Marginal and conditional (Mondrian) coverage reviewed. Efficiency means average set size (Sec. 3.2). No treatment of dependence across outputs.

## Datasets and numbers
None of its own (survey). Footnote 1 recommends about 1000 calibration samples (citing Angelopoulos and Bates 2023). Footnote 2 reports arXiv papers containing "conformal prediction" rising from 16 in 2018 to 224 in 2023.

## Overlap with LinguaRisk
Background only. Useful as a citable statement that Mondrian/conditional CP and equalised coverage are the standard NLP-facing tools (Sec. 4.1, 6.3), and that conditional coverage cannot be had for free. Absence of multilingual material in this survey is weak evidence of a gap, not proof; see literature_review.md for other work found.
