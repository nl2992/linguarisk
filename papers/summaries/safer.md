# SAFER: Risk-Constrained Sample-then-Filter in LLMs (key: safer)

Wang, Fan, Wang. ICLR 2026, arXiv 2510.10193v3 (header of extracted text).

**Read depth.** Read in full: abstract, Sections 1-5, Limitation, reproducibility statement, Tables 1 and Figures 2-6 captions and discussion. Not read: Appendices B-E (proofs of Eq. 5, 14, 15; extra datasets, black-box GPT-4o-mini results, ScienceQA, MMVet).

## Problem and estimand
Open-ended QA. For each question, sample up to M answers; an answer is admissible if a relevance score A(y_hat, y*) >= lambda_A. Goal (Eq. 1): with probability >= 1-delta over the calibration draw, test-time probability that no answer in the final set is admissible is <= epsilon. Not a multilingual or multi-output problem.

## Method
Stage I (Sec. 3.2): calibrate a sampling budget s_hat by a Clopper-Pearson upper confidence bound on the miscoverage of size-s sets (Eqs. 4-6), abstain if even s=M cannot reach risk alpha. This is a Learn-then-Test style step. Stage II (Sec. 3.3): on calibration items that have an admissible answer within s_hat samples, choose an uncertainty threshold t_hat by conformal risk control with level beta (Eq. 13). Composition: risk <= alpha + beta - alpha*beta (Eq. 15), with probability >= 1-delta.

## Guarantee type
Two-stage marginal risk control, PAC-style in stage I (high probability over calibration), expected risk in stage II. Risk levels compose by a product bound. This is composition across stages, not simultaneity across parallel outputs. Exchangeability required; stated as limitation under shift.

## Dependence handling and efficiency
Dependence between the two stages is handled by conditioning (stage II calibrates only on items that passed stage I). Efficiency is set size after filtering. Example: set size falls from 7.9 to 5.5 at beta=0.1 on TriviaQA with Llama-3.1-8B (Sec. 4.2, Fig. 4).

## Experiments
TriviaQA, ScienceQA (closed-book), CoQA (open-book), plus MMVet in the appendix. Five LLMs: LLaMA-3.1-8B-Instruct, OpenChat-3.5, Qwen2.5-3B/7B/14B-Instruct (Sec. 4.1). Split 0.5 calibration/test, delta = 0.05. Compared with TRON for sampling-stage risk (Fig. 3): TRON exceeds the target at alpha=0.03 (EER > 0.06 for OpenChat on TriviaQA, Sec. 4.2). Table 1: test EER stays under the bound alpha+beta-alpha*beta across beta in 0.05-0.40, e.g. TriviaQA alpha=0.05, beta=0.05, bound 0.0975, observed 0.0771-0.0890 across models.

## Multilingual?
No. English QA datasets only.

## Overlap with LinguaRisk
Low. Relevant as (a) an LLM-UQ paper that composes risk control rather than conformalises a score vector, (b) a template for a high-probability (PAC-style) statement via Clopper-Pearson, which charter.md says is not yet implemented for M2, and (c) evidence that LTT/CRC composition across stages is accepted at ICLR level. It is not a comparator for simultaneous coverage across languages.

## Caveats
Appendix proofs not checked, so I take Eq. 5, 14, 15 as stated. The number of random splits behind Table 1 was not found in the sections I read. Reported standard deviations are about 0.01-0.02.
