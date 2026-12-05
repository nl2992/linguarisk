"""Write paper/tables.tex from committed CSVs (no hand-typed numbers). L=8, N=400, alpha=0.10, passage-split runs (_pfix)."""
import pathlib
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
CELLS = [("Belebele", "Qwen2.5-3B", "Qwen2.5-3B-Instruct", "qwen3b"), ("Belebele", "Qwen2.5-1.5B", "Qwen2.5-1.5B-Instruct", "qwen1p5b"),
         ("Belebele", "Qwen3-1.7B", "Qwen3-1.7B", "qwen3_1p7b"), ("Belebele", "SmolLM3-3B", "SmolLM3-3B", "smollm3"),
         ("XNLI", "Qwen2.5-3B", "xnli_Qwen2.5-3B-Instruct", "xnli_qwen3b"), ("XNLI", "Qwen2.5-1.5B", "xnli_Qwen2.5-1.5B-Instruct", "xnli_qwen1p5b"),
         ("XNLI", "Qwen3-1.7B", "xnli_Qwen3-1.7B", "xnli_qwen3_1p7b"), ("XNLI", "SmolLM3-3B", "xnli_SmolLM3-3B", "xnli_smollm3"),
         ("XNLI fresh", "Qwen2.5-3B", None, "xnli2_qwen3b"), ("XNLI fresh", "Qwen2.5-1.5B", None, "xnli2_qwen1p5b"),
         ("XNLI fresh", "Qwen3-1.7B", None, "xnli2_qwen3_1p7b")]
BS = chr(92)
(ROOT / "paper").mkdir(exist_ok=True)
r1, r2, r3 = [], [], []


def f1(v):
    t = f"{v:+.1f}"
    return "0.0" if t in ("+0.0", "-0.0") else t


for bench, model, pl, tag in CELLS:
    d = pd.read_csv(ROOT / f"artifacts/tables/eb_v2_raw_{tag}_pfix.csv")
    g = d[(d.nlang == 8) & (d.N == 400) & (d.alpha == 0.10)].groupby("method")[["size", "joint_cov"]].mean()
    if pl:
        c = pd.read_csv(ROOT / f"artifacts/tables/perlang_coverage_{pl}.csv").set_index("L").loc[8]
        r1.append(f"{bench} & {model} & {c.per_language_joint_cov:.3f} & {g.joint_cov['B4']:.3f} & {g.joint_cov['B9']:.3f} {BS}{BS}")
    pct = lambda a, b: 100 * (g["size"][a] / g["size"][b] - 1)
    r2.append(f"{bench} & {model} & {g['size']['B4']:.2f} & {g['size']['M2']:.2f} & {g['size']['B9']:.2f} & {f1(pct('M2', 'B4'))} & {f1(pct('B9', 'B4'))} & {f1(pct('B9', 'M2'))} {BS}{BS}")
    r3.append(f"{bench} & {model} & {g['size']['B4']:.2f} & {f1(pct('B3', 'B4'))} & {f1(pct('B6', 'B4'))} & {f1(pct('B8_SCO', 'B4'))} & {f1(pct('CL', 'B4'))} {BS}{BS}")

t1 = r"""\begin{table}[t]
\centering\footnotesize\setlength{\tabcolsep}{3pt}
\begin{tabular}{llccc}
\toprule
Data & Model & Per-lang. & B4 & B9 \\
\midrule
""" + "\n".join(r1) + r"""
\bottomrule
\end{tabular}
\caption{Joint test coverage at $L=8$, $N=400$, nominal $0.90$. Per-language calibration misses the target in every cell; the joint threshold (B4) and the temperature variant (B9) have mean empirical coverage close to it.}
\label{tab:cov}
\end{table}
"""
t2 = r"""\begin{table*}[t]
\centering\small
\begin{tabular}{llcccccc}
\toprule
Benchmark & Model & B4 size & M2 size & B9 size & M2 vs B4 (\%) & B9 vs B4 (\%) & B9 vs M2 (\%) \\
\midrule
""" + "\n".join(r2) + r"""
\bottomrule
\end{tabular}
\caption{Mean total set size over eight languages ($L=8$, $N=400$, $\alpha=0.10$, 200 replicates) and relative differences; negative means smaller. Replicates re-partition one fixed pool of passages, so the differences reflect split randomness only. ``XNLI fresh'' is the second 300-premise subset drawn for the confirmation test.}
\label{tab:size}
\end{table*}
"""
t3 = r"""\begin{table*}[t]
\centering\footnotesize\setlength{\tabcolsep}{3pt}
\begin{tabular}{llccccc}
\toprule
Data & Model & B4 size & B3 & B6 & B8 & CL \\
\midrule
""" + "\n".join(r3) + r"""
\bottomrule
\end{tabular}
\caption{Set size of the remaining baselines relative to B4 (\%, $L=8$, $N=400$, $\alpha=0.10$); positive means larger than B4. B3: Bonferroni; B6: development-normalised scales; B8: scaling-score rectangle; CL: learned weights.}
\label{tab:base}
\end{table*}
"""
t1b = t1.replace("tab:cov", "tab:covrow").replace("Joint test coverage at", "Row-level grid: joint test coverage at")
d14 = pd.read_csv(ROOT / "artifacts/tables/a14_baselines.csv")
g7c = pd.read_csv(ROOT / "artifacts/tables/a7_grid.csv")
g7c = g7c[(g7c.alpha == 0.10) & (g7c.L == 8)]
rc = []
for (bench, model), d in g7c.groupby(["bench", "model"], sort=False):
    d = d.set_index("arm")
    b4 = d14[(d14.bench == bench) & (d14.model == model) & (d14.arm == "B4")].iloc[0]
    rc.append(f"{bench} & {model} & {d['cov']['PL']:.3f} & {d['cov']['B4']:.3f} [{b4.cov_lo:.2f}, {b4.cov_hi:.2f}] & {d['cov']['B9']:.3f} {BS}{BS}")
t1 = r"""\begin{table}[t]
\centering \scriptsize \setlength{\tabcolsep}{2pt}
\begin{tabular}{llccc}
\toprule
Data & Model & Per-lang. & B4 [95\% interval] & B9 \\
\midrule
""" + "\n".join(rc) + r"""
\bottomrule
\end{tabular}
\caption{Joint test coverage on independent units at $L=8$, nominal $0.90$ (one item per passage or premise, one frozen role assignment, 100 or 200 development and calibration items; single split, so deviations such as 0.83 are not evidence of invalidity). The bracketed interval for B4 is the 2.5 to 97.5 percentile of coverage over 200 refit bootstrap draws within roles (the A14 run); it reflects item sampling and refitting and is wide because test sets have 288 to 400 items. Per-language calibration misses the target in every cell; B4 and B9 are near it, with B9 below B4 in several Belebele cells. The row-level grid is in Table~\ref{tab:covrow} (appendix).}
\label{tab:cov}
\end{table}
"""
(ROOT / "paper/tables.tex").write_text(t1, encoding="utf-8")
(ROOT / "paper/tables_size.tex").write_text(t1b + "\n" + t2, encoding="utf-8")
(ROOT / "paper/tables_app.tex").write_text(t3, encoding="utf-8")
a5 = pd.read_csv(ROOT / "artifacts/tables/a5_ablation.csv")
r4 = []
for _, x in a5.iterrows():
    r4.append(f"{x.bench} & {x.model} & {x.size_B4:.1f} & {x.size_BS:.1f} & {x.size_B9:.1f} & {f1(x.B9_vs_B4)} [{x.B9_vs_B4_lo:.0f}, {x.B9_vs_B4_hi:.0f}] & {f1(x.B9_vs_BS)} & {x.cov_B4:.2f} & {x.cov_B9:.2f} {BS}{BS}")
a6p = pd.read_csv(ROOT / "artifacts/tables/a6_primary.csv").set_index("model")
a6g = pd.read_csv(ROOT / "artifacts/tables/a6_grid.csv")
for model in a6p.index:
    g6 = a6g[(a6g.model == model) & (a6g.alpha == 0.10)].set_index("arm")
    x = a6p.loc[model]
    r4.append(f"XNLI v3 & {model} & {g6['size']['B4']:.1f} & {g6['size']['BS']:.1f} & {g6['size']['B9']:.1f} & {f1(x.B9_vs_B4)} [{x.lo:.0f}, {x.hi:.0f}] & {f1(x.B9_vs_BS)} & {x.cov_B4:.2f} & {x.cov_B9:.2f} {BS}{BS}")
t4 = r"""\begin{table*}[t]
\centering\footnotesize\setlength{\tabcolsep}{3pt}
\begin{tabular}{llccccccc}
\toprule
Data & Model & B4 & BS & B9 & B9 vs B4 (\%) [95\% CI] & B9 vs BS (\%) & Cov B4 & Cov B9 \\
\midrule
""" + "\n".join(r4) + r"""
\bottomrule
\end{tabular}
\caption{Independent-unit check ($L=8$, $\alpha=0.10$): one item per passage or premise, one frozen role assignment (100 development and 100 calibration items; XNLI v3: 200 and 200, 400 test); intervals from 1{,}000 bootstrap draws over items that refit temperatures and thresholds. Sizes are mean total set sizes on test; no Holm-adjusted contrast is significant. BS: one shared temperature.}
\label{tab:a5}
\end{table*}
"""
(ROOT / "paper/tables_a5.tex").write_text(t4, encoding="utf-8")

g7 = pd.read_csv(ROOT / "artifacts/tables/a7_grid.csv")
r5 = []
for (bench, model), d in g7[(g7.alpha == 0.10) & (g7.arm == "B4")].groupby(["bench", "model"], sort=False):
    d = d.set_index("L")
    p8 = g7[(g7.alpha == 0.10) & (g7.arm == "PL") & (g7.L == 8) & (g7.bench == bench) & (g7.model == model)].iloc[0]
    r5.append(f"{bench} & {model} & " + " & ".join(f"{d.le2[L]:.2f}" for L in (1, 2, 4, 8)) + f" & {d.full[8]:.2f} & {p8.le2:.2f} {BS}{BS}")
t5 = r"""\begin{table}[t]
\centering\footnotesize\setlength{\tabcolsep}{3pt}
\resizebox{\columnwidth}{!}{\begin{tabular}{llcccccc}
\toprule
 &  & \multicolumn{4}{c}{B4: $\le 2$ options, all languages} & B4 full & PL \\
Data & Model & $L{=}1$ & 2 & 4 & 8 & set, $L{=}8$ & $\le 2$, $L{=}8$ \\
\midrule
""" + "\n".join(r5) + r"""
\bottomrule
\end{tabular}}
\caption{Usefulness on independent units ($\alpha=0.10$, one frozen role assignment, point estimates). Share of test items whose joint set has at most two options in every language, by number of languages $L$; share of item-language pairs with the full option list ($L=8$); and the same at-most-two share for per-language calibration (PL), which does not reach 0.90 joint coverage.}
\label{tab:use}
\end{table}
"""
(ROOT / "paper/tables_use.tex").write_text(t5, encoding="utf-8")


# A14: baselines on independent units (appended; text written literally)
d14 = pd.read_csv(ROOT / "artifacts/tables/a14_baselines.csv")
cols14 = ["B3", "B6", "B8_SCO", "CL", "M2", "BS", "B9"]
r6 = []
for (bench, model), d in d14.groupby(["bench", "model"], sort=False):
    d = d.set_index("arm")
    cells14 = []
    for a in cols14:
        mark = "*" if d["verdict"][a] == "smaller" else ""
        cells14.append(f1(d["rel_vs_B4"][a]) + mark + f" ({(d['cov'][a] - d['cov']['B4']) * 100:+.0f})")
    r6.append(f"{bench} & {model} & {d['size']['B4']:.1f} ({d['cov']['B4']:.2f}) & " + " & ".join(cells14) + f" {BS}{BS}")
t6 = (BS + "begin{table*}[t]\n" + BS + "centering" + BS + "scriptsize" + BS + "setlength{" + BS + "tabcolsep}{2pt}\n"
      + BS + "begin{tabular}{llcccccccc}\n" + BS + "toprule\nData & Model & B4 size & B3 & B6 & B8 & CL & M2 & BS & B9 " + BS + BS + "\n" + BS + "midrule\n"
      + "\n".join(r6) + "\n" + BS + "bottomrule\n" + BS + "end{tabular}\n"
      + BS + "caption{Equal-budget comparison on independent units ($L=8$, $" + BS + "alpha=0.10$; roles as in Table~" + BS + "ref{tab:a5}). Mean total set size of B4 (joint test coverage in parentheses) and the relative size of each other method against B4 (percent; positive means larger), with the difference in observed joint test coverage on the single frozen split from B4, in percentage points, in parentheses (not the bootstrap-mean difference used by the starring rule, which is descriptive and does not establish matched coverage). "
      + "A star marks the only cell-method pair whose bootstrap interval (200 refit draws) lies entirely below zero with coverage within 0.02 of B4; the interval is wide for most other negative entries (for example M2 on Qwen2.5-3B: $-15.2$, interval $-33.1$ to $+26.1$), so those are inconclusive, not equivalent. "
      + "B3: Bonferroni; B6: development-normalised scales; B8: scaling-score rectangle; CL: learned weights; M2: development-optimised scales; BS: shared temperature; B9: per-language temperatures.}\n"
      + BS + "label{tab:indbase}\n" + BS + "end{table*}\n")
(ROOT / "paper/tables_ind.tex").write_text(t6, encoding="utf-8")

print("ok", len(r1), len(r2))


# A15: usefulness criterion sensitivity (appendix)
s15 = pd.read_csv(ROOT / "artifacts/tables/a15_summary.csv")
NAMES15 = {"c1": "at most 2 options in every language", "c2": "at most 2 options in at least 6 of 8 languages", "c3": "every language pruned at least one option",
           "c4": "mean share of languages with at most 2 options", "c5": "mean normalised pruning", "c1_pairs": "c1 for two-language bundles (all pairs)"}
r7 = []
for c in ["c1", "c2", "c3", "c4", "c5", "c1_pairs"]:
    b = s15[(s15.arm == "B4") & (s15.crit == c)].iloc[0]
    if c == "c1_pairs":
        r7.append(f"{c.replace('_', ' ')}: {NAMES15[c]} & {b['median']:.2f} ({b['min']:.2f} to {b['max']:.2f}) & -- & {b['verdict']} {BS}{BS}")
    else:
        p = s15[(s15.arm == "PL") & (s15.crit == c)].iloc[0]
        r7.append(f"{c}: {NAMES15[c]} & {b['median']:.2f} ({b['min']:.2f} to {b['max']:.2f}) & {p['median']:.2f} ({p['min']:.2f} to {p['max']:.2f}) & {b['verdict']} {BS}{BS}")
t7 = (BS + "begin{table*}[t]\n" + BS + "centering" + BS + "footnotesize\n" + BS + "begin{tabular}{lccc}\n" + BS + "toprule\nCriterion & B4: median (range) & PL: median (range) & B4 reading " + BS + BS + "\n" + BS + "midrule\n"
      + "\n".join(r7) + "\n" + BS + "bottomrule\n" + BS + "end{tabular}\n"
      + BS + "caption{Sensitivity of the usefulness criterion (addendum A15; $L=8$, $" + BS + "alpha=0.10$ except the last row, which uses $L=2$; median and range over the 14 independent-unit cells). "
      + "The reading rule was fixed before the analysis: ``rarely meets'' if the median is below 0.20, ``informative'' if at least 0.50, otherwise no verdict. PL does not reach the joint coverage target (0.51 to 0.74), so its higher values are not comparable.}\n"
      + BS + "label{tab:a15}\n" + BS + "end{table*}\n")
(ROOT / "paper/tables_a15.tex").write_text(t7, encoding="utf-8")


# A16: role-assignment sensitivity and coverage-aware trade-offs (appendix)
g16 = pd.read_csv(ROOT / "artifacts/tables/a16_roles.csv")
raw16 = pd.read_csv(ROOT / "artifacts/tables/a16_roles_raw.csv")
r8 = []
for a in (0.05, 0.10, 0.20):
    for arm in ("B3", "BS", "B9"):
        x = g16[(g16.arm == arm) & (g16.alpha == a)]
        n_gain, n_cost, n_larger = (x.label == "size gain").sum(), (x.label == "coverage cost").sum(), (x.label == "larger").sum()
        r8.append(f"{a:.2f} & {arm} & {n_gain} & {n_cost} & {n_larger} & {x.rel_vs_B4.median():+.1f} ({x.rel_vs_B4.min():+.1f} to {x.rel_vs_B4.max():+.1f}) & {x.cov_diff_B4.median() * 100:+.1f} {BS}{BS}")
c4 = g16[(g16.arm == "B4") & (g16.alpha == 0.10)]
t8 = (BS + "begin{table}[t]\n" + BS + "centering" + BS + "scriptsize" + BS + "setlength{" + BS + "tabcolsep}{2pt}\n" + BS + "begin{tabular}{llccccc}\n" + BS + "toprule\n"
      + "$" + BS + "alpha$ & Arm & Gain & Cost & Larger & Size vs B4 (" + BS + "%) & Cov. (pp) " + BS + BS + "\n" + BS + "midrule\n" + "\n".join(r8) + "\n" + BS + "bottomrule\n" + BS + "end{tabular}\n"
      + BS + "caption{Coverage-aware trade-off averaged over 100 random role assignments per cell (addendum A16; 14 cells, $L=8$). Gain: mean size below B4 with mean coverage within 0.02 of B4; Cost: smaller but coverage differs by more than 0.02; Larger: not smaller. "
      + "The size column gives the median (range) over cells and the last column the median coverage difference in percentage points. The assignments re-use the same item pools, so this is a descriptive average, not an independent confirmation. "
      + f"Mean B4 coverage at $" + BS + f"alpha=0.10$ lies between {c4['cov'].min():.3f} and {c4['cov'].max():.3f} in all 14 cells; individual assignments range over {raw16.loc[(raw16.arm == 'B4') & (raw16.alpha == 0.10), 'cov'].min():.3f} to {raw16.loc[(raw16.arm == 'B4') & (raw16.alpha == 0.10), 'cov'].max():.3f}.}}\n"
      + BS + "label{tab:a16}\n" + BS + "end{table}\n")
(ROOT / "paper/tables_a16.tex").write_text(t8, encoding="utf-8")
