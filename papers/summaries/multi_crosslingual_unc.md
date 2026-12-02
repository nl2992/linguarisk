# Estimating Uncertainty from Reasoning: Multi- and Crosslingual MCQA Performance in LLMs (key: multi_crosslingual_unc)

Alfarano, Bacciu, Mansour, Mantrach, Federico (Amazon). Findings of EMNLP 2026, pp. 18275-18292 (header of extracted text).

**Read depth.** Read in full: abstract, Sections 1-6 (RQ1-RQ5), Table 1, limitations. Not read: appendices A-M (method definitions, per-language tables, quantisation, ECE).

## Problem and estimand
Does uncertainty estimation (UE) transfer to 22 languages? Metric is AUROC of an uncertainty score against MCQA answer correctness (Sec. 3). It is a ranking/discrimination estimand, not a coverage or risk-control one.

## Method and setup
Nine UE methods (Token Entropy, Max Prob, Self Certainty, Self Verbalized, Lexical Similarity, Semantic Entropy with Jaccard clustering, three graph-based ones), computed on a chain-of-thought trace (about 150 words) before the answer, via LM-Polygraph (Sec. 3). Data: Global-MMLU (4 options) and MMLU-ProX (10 options), 22 shared languages, parallel, 100 questions per category, 600 + 1,400 = 2,000 questions, 44,000 language-specific instances (Sec. 3). Nine models: five Gemma3 (0.27B-27B), three Qwen3 (4B, 30B-A3B, 235B-A22B), Claude Sonnet 4.5.

## Results (location in parentheses)
- RQ1 (Fig. 3, Gemma3-27B and Qwen3-235B): Self Verbalized best, mean AUROC 0.72; Token Entropy 0.71; Self Certainty 0.70; Max Prob 0.68, dropping to 0.56 on Yoruba and 0.57 on Telugu. Eccentricity and Semantic Entropy reach 0.49 and 0.50 on Yoruba.
- RQ2 (Figs. 4-5): Self Verbalized 0.65 to 0.66 to 0.77 across Qwen3 4B, 30B, 235B; Gemma3 at or below 1B sits at about 0.50.
- RQ3 (Fig. 6): reasoning in English raises mean AUROC from 0.68 to 0.72; Yoruba 0.58 to 0.68, Swahili 0.58 to 0.64, Nepali 0.66 to 0.71.
- RQ4 (Fig. 7): cross-lingual answer options leave AUROC at 0.68 vs 0.67.
- RQ5 (Table 1, Sonnet 4.5, Self Verbalized, percent of 44,000 samples): no filtering accuracy 86.5; t_EN 91.2; t_GLOBAL 92.4; t_LANG 93.0; Oracle 93.4. Thresholds chosen by F1 for error detection on one dataset and tested on the other.

## Guarantee type
None. No conformal or risk-control statement. Thresholds are tuned by F1, so there is no coverage or error-rate certificate. A search of the extracted text for "conformal" and "guarantee" returned no matches, so the paper does not use conformal prediction.

## Dependence handling
Items are parallel across languages but the study treats per-language AUROC separately and aggregates; no joint analysis of the same item across languages. The BH-FDR correction (Sec. 3) is applied across languages for significance tests.

## Efficiency optimisation
Not applicable (threshold F1 only).

## Relevance and overlap with LinguaRisk
Moderate as context, low as a competitor. It is the nearest multilingual UE study and the one LinguaRisk's introduction should position against: it shows (i) language-specific thresholds help (t_LANG vs t_EN, Table 1), which motivates per-language scaling, and (ii) generation language matters (RQ3), which is a confounder if LinguaRisk prompts differ by language. It supplies no joint-across-language guarantee. Parallel structure (every question in all 22 languages) matches the item-level exchangeable unit assumed in charter.md.

## Weaknesses to note
Per-language AUROC across languages can be driven by differences in accuracy (they run a control keeping answers identical, 88.4 percent of aligned questions, Sec. 4 RQ3). Table 1 is for one model and one UE method. Benchmarks derive from MMLU, so contamination caveat is stated by the authors (Sec. 6). Sampled questions, not full datasets.
