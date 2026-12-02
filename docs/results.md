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
