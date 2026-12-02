# Charter
Can multilingual LMs give efficient *simultaneous* reliability guarantees across linguistic variants of the same semantic item?

## Estimands
1. Average marginal coverage across languages. 2. Per-language marginal coverage. 3. Simultaneous (all-L) coverage over a fixed family. 4. Worst-language reliability. 5. Reliability of selective single-answer predictions. Never conflated.

## Theory / formal statements
**Exact statement used (B4/B6/M2).** Let semantic items be the exchangeable unit, s_{i,l}=1-p_l(true option). For *fixed* positive scales w (chosen on development items disjoint from calibration items), set c = the ceil((n+1)(1-a))-th smallest of max_l s_{i,l}/w_l over the n calibration items and q_l = c*w_l. Then P(s_{test,l} <= q_l for all l) >= 1-a (finite-sample, marginal over calibration and test). Proof: the scalar max_l s/w is exchangeable across items given w; standard split-conformal rank argument. M2 only changes w using dev data, so validity is unaffected; the claim is *efficiency*, not validity. Unseen-language transfer carries **no** guarantee. A high-confidence (PAC-style) statement conditional on the calibration sample needs a separate beta-quantile correction and is not yet implemented.
