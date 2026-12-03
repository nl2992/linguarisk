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
\caption{Joint test coverage at $L=8$, $N=400$, nominal $0.90$. Per-language calibration misses the target in every cell; the joint threshold (B4) and the temperature variant (B9) hold it.}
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
(ROOT / "paper/tables.tex").write_text(t1 + "\n" + t2, encoding="utf-8")
(ROOT / "paper/tables_app.tex").write_text(t3, encoding="utf-8")
print("ok", len(r1), len(r2))
