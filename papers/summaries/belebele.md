# The Belebele Benchmark: Parallel Reading Comprehension in 122 Language Variants (key: belebele)

Bandarkar et al. (Meta AI and others). ACL 2024 long papers, pp. 749-775.

**Read depth.** Read: abstract, Sections 1-5.2 (dataset construction, quality assurance, translation, models, Table 2, Table 3, scaling and tokenisation discussion). Skimmed: Limitations and ethics (keyword search only). Not read: Appendix A.5-A.7 per-language results.

## What it is
900 four-option multiple-choice reading-comprehension questions, 488 distinct passages from FLORES-200, 1-2 questions per passage, parallel across 122 language variants, 109,800 rows in total (Sec. 3.5, Table 1). 115 distinct languages ignoring script, 29 scripts, 27 families. Five Indo-Aryan languages appear in both native and romanised script, and Arabic is in two forms (Sec. 3.3). Built end to end with human experts, no machine translation (Sec. 3.3). Questions written in English then translated (Sec. 3).

## Quality evidence
Bag-of-words logistic regression reaches 0.28 (chance 0.25) vs 0.44 on MCTest (Sec. 3.2). t-test p = 0.81 for correct vs wrong answer features (Sec. 3.2). Human accuracy 97.6 on a 4-author English sample (about 30 questions each, 95 percent CI [93.1, 99.5]), Sec. 5.1 and footnote 8. About 20 percent of questions filtered in the final annotation iteration (Sec. 3.2).

## Headline model results (Table 2, average over 122 variants, accuracy)
Llama 2 70B 5-shot 48.0 (English 90.9); GPT-3.5-turbo zero-shot 51.1 (English 87.7); XLM-V large Translate-Train-All 60.2; InfoXLM large Translate-Train-All 60.0. Share of languages above 70 percent: Llama 2 70B 26.2, GPT-3.5-turbo 29.2, XLM-V large 32.8. Translate-Test on 91 languages lifts Llama-2-chat 70B from 44.1 to 57.1 (Table 3).

## Relevance to LinguaRisk
It is a candidate data source, not a method paper. It supplies parallel items with a one-to-one semantic mapping across L variants, which is exactly the "same semantic item" structure. Caveats for the statistics:
1. The exchangeable unit. Two questions often share a passage (Sec. 3.5), so questions are not independent. Dev/calibration/test splits should be by passage (488 units), not by question (900), or the item-level exchangeability assumption in charter.md is violated. This is a concrete, checkable risk.
2. Translated, not native: translationese is a stated concern (Sec. 3.3, Limitations). Cross-language score dependence across variants is inflated by shared English source, which flatters joint calibration relative to genuinely independent per-language tasks.
3. Two script variants of one language, so L counts variants, not languages.
4. Only 900 items, so n_dev + n_cal + n_test is small. A 90 percent joint coverage target with n_cal in the low hundreds has quantile granularity of about 1/(n+1).
5. FLORES passages come from Wikinews, Wikijunior, WikiVoyage, possible pre-training exposure (author caveat about GPT-3.5, footnote 5).

Not multilingual-conformal and no uncertainty analysis. Overlap with LinguaRisk method: none; overlap on data: high.
