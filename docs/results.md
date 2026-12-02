# Results

Only smoke results exist.

Synthetic aligned scores (SMOKE ONLY; not evidence about real models), alpha=0.10, 100 reps, n_cal=n_dev=200. L=8 languages: marginal-calibrated B2 gives joint coverage 0.712 (worst-language 0.876) vs 0.90 target; B4 0.901 at total set size 28.03; B6 25.35; **M2 24.92 (-11.1% vs B4)**; Bonferroni 27.54 (over-covers at 0.956). Artifact: artifacts/tables/pilot_smoke_synthetic.csv. Total sizes near 32 mean sets are close to the full option list: the synthetic skills are low; real efficiency is an open question.

## EB-v1 primary result (SYNTHETIC; protocol docs/protocol_equalbudget_v1.md, hash in decision_log.md)
N = 400 total labelled items, dev 50% for B6/CL/M2, alpha = 0.10, 36 scenarios x 100 paired replicates, 2,000 test items per replicate. Artifacts: artifacts/tables/eb_v1_raw_primary.csv, eb_v1_decision_primary.csv.

Mean over all scenarios (joint coverage / mean total set size):
B3 Bonferroni 0.939 / 32.71; B4 max-score 0.900 / 31.34; B6 dev-normalised 0.900 / 31.27; B8-SCO 0.903 / 31.01; CL (Cleaveland-style) 0.900 / 30.96; **M2 0.900 / 30.64**. All joint-coverage targets met; Bonferroni and SCO are conservative.

Pre-declared decision rule applied to M2 vs the best valid comparator in each scenario (+/-3% equivalence margin): **win 1, loss 1, equivalent 28, inconclusive 6**. The rule's band for "wins < 6" is: M2 is not distinguished from the normalisers under this design. The one win (L=4, rho=0, mixed profile, -4.8% vs B6) and the one loss (L=4, rho=0.9, homogeneous, +3.3% vs B8-SCO) are single scenarios of 36.

Reading: on average M2 is about 1% smaller than the best normaliser (CL 30.96, SCO 31.01), which is inside the margin. Plain max-score is only about 2.2% larger than M2 and 1.2% larger than CL, so **the premise that standard joint calibration is materially inefficient is not met in this synthetic grid** (go/no-go item 2). The grid has per-language top-1 accuracy of about 0.38 to 0.84 at L=8 (base skills), and sets near the full option list because 90% joint coverage over 4-16 languages needs wide sets.
Not shown: whether real LLM logits (heavier tails, discrete confusions, language families) behave differently. Synthetic results are plumbing and a first design check, not evidence about models.

## EB-v1 secondary sensitivities (SYNTHETIC; pre-declared, no decision weight) and one post-hoc run
Mean total set size over the 36 scenarios (all methods keep joint coverage within about 0.903 of target; M2 coverage 0.899-0.950 as targeted). Outcome counts are M2 vs the best valid normaliser per scenario, +/-3% margin.

| Run | B4 | B6 | B8-SCO | CL | M2 | win / equiv / inconclusive / loss |
|---|---|---|---|---|---|---|
| primary N=400, dev 50%, alpha .10 | 31.34 | 31.27 | 31.01 | 30.96 | 30.64 | 1 / 28 / 6 / 1 |
| N=200 | 31.42 | 31.87 | 31.55 | 31.38 | 31.35 | 1 / 22 / 7 / 6 |
| N=800 | 31.31 | 30.80 | 30.69 | 30.78 | 30.28 | 1 / 35 / 0 / 0 |
| dev 25% (N=400) | 31.34 | 31.82 | 31.01 | 31.18 | 31.19 | 1 / 20 / 5 / 10 |
| alpha .05 (N=400) | 33.52 | 34.00 | 33.17 | 33.23 | 32.93 | 1 / 32 / 2 / 1 |
| **POST HOC** skill x1.5 (N=400) | 25.11 | 26.05 | 25.51 | 24.77 | **23.62** | **17** / 8 / 4 / 7 |

Reading (not pre-declared for the last row): M2 has a small, steady edge once the labelled budget is large enough to pay for its dev split (N=800: about 1.3% below the best normaliser, never worse), is penalised when the budget is small or the dev share is small (N=200: 6 losses; dev 25%: 10 losses), and in the post-hoc more-informative-model regime it is about 4.7% below CL and 6% below B4 on average, winning 17 of 36 scenarios and losing 7. Under the original rule's wording (wins >= 12 and losses <= 6) that row would just miss on losses (7 > 6). The post-hoc run was chosen after seeing that the base grid showed little room, so it is a hypothesis for a confirmatory test, not a result.

Consequence: the equal-budget claim is **regime-dependent, not absent**. The base protocol's verdict stands (no efficiency claim at N=400 with base-strength models), and there is a specific, testable regime (informative models, enough labelled items) where M2 may matter. Real logits decide whether that regime is where Belebele models live.
