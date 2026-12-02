# MuBench: Assessment of Multilingual Capabilities of LLMs Across 61 Languages (key: mubench)

Han, Zhang, Chen, Liu, Pechenizkiy, Fang, Zheng. Findings of ACL 2026, pp. 16163-16192.

**Read depth.** Read: abstract, Sections 1-3.3 (data pipeline, statistics, quality control), 4.1-4.3 (models, Table 5, per-language performance, MLC), Limitations. Skimmed: Figures 3-4 (heat-map text only), appendix section headings. Not read: Appendices A-D in detail (language tables, MLC tables, parallel-corpus study).

## What it is
Parallel benchmark, 61 languages, 12 tasks (SNLI, MultiNLI, StoryCloze, WinoGrande, BMLAMA, MMLU, MMLU-Pro, HellaSwag, ARC-Easy, ARC-Challenge, GPQA, TruthfulQA), 3,921,751 final samples (Table 2). Built by GPT-4o translation of English benchmarks, with back-translation semantic-consistency scoring (1-5), a translation-purity score, and a cultural-sensitivity filter (Sec. 3.1). Samples dropped in one language are dropped in all (Sec. 3.2), so alignment is exact. Variants: local template, English template, cloze, and synthetic code-switched MIX.

## Quality control numbers
Human evaluation of 2,000 samples per language over 17 languages, plus 100 matched MMMLU samples in 9 languages: no significant difference on 8 of 9 languages, Chinese the exception (semantic consistency 3.85 vs 4.31 for MMMLU, p < 0.001, Table 3). All-language means 4.71 vs 4.74 consistency, 4.75 vs 4.73 purity. GPT-4o self-scores are lower than human (Table 4, e.g. Thai consistency 3.887 vs 4.865). Culturally sensitive samples removed: 48,212 of 4,332,611 (Table 2).

## Results
Table 5: gpt-4o-2024-05-13 loses 11.18 on MNLI, 10.75 on HellaSwag, 10.35 on WinoGrande relative to English. Base-model gaps are larger (e.g. Qwen3-8B-Base BMLAMA -24.70, HellaSwag -28.02). Notable weak languages for GPT-4o: Tagalog, Burmese (Sec. 4.2). Gemma-3-27B best open model. Many base models are near chance on MMLU (26-36 percent), which limits informative scores.
MLC (multilingual consistency, Sec. 4.3): fraction of items where two languages give the same top-1 option, MLC(l,l') = (1/N) sum 1[c_i = c'_i]. Relative MLC normalises by mean accuracy. Strong intra-family consistency (Germanic, Romance, Slavic, Indo-Aryan, Austronesian, Dravidian), Croatian-Serbian near perfect.

## Relevance to LinguaRisk
- Data: parallel items across L up to 61 give the cleanest testbed for scaling L and showing the marginal-to-joint deterioration (E1/E2 in the dossier). MLC is a ready measure of cross-language dependence of the top-1 decisions, directly relevant to how much a max-score can gain over Bonferroni.
- The structured dependence (family blocks) predicts that gains from joint calibration depend on which languages are included. That is a design variable for the experiments, and also an argument for treating language-pair correlation as an explicit covariate.
- Risks: machine translation by one system induces shared artefacts across languages (inflated dependence); GPT-4o judging of translation quality is not independent of GPT-4o translation; code-switched MIX is synthetic (stated limitation); human validation covers 17 of 61 languages (stated limitation).
- No uncertainty quantification or coverage statistic in the paper. Overlap with LinguaRisk methods: none.
