# Experiment tracker
| id | description | type | status | artifact |
|---|---|---|---|---|
| S0 | LinguaRisk synthetic smoke (CPU): joint-coverage deterioration and M2 efficiency shape reproduced. | synthetic/CPU smoke | done | artifacts/tables/ |
| P1 | Pilot (real model outputs) | pilot | NOT STARTED | n/a |

Smoke result: Synthetic aligned scores (SMOKE ONLY; not evidence about real models), alpha=0.10, 100 reps, n_cal=n_dev=200. L=8 languages: marginal-calibrated B2 gives joint coverage 0.712 (worst-language 0.876) vs 0.90 target; B4 0.901 at total set size 28.03; B6 25.35; **M2 24.92 (-11.1% vs B4)**; Bonferroni 27.54 (over-covers at 0.956). Artifact: artifacts/tables/pilot_smoke_synthetic.csv. Total sizes near 32 mean sets are close to the full option list: the synthetic skills are low; real efficiency is an open question.
