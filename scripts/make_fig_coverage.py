"""Figure 2 (data): joint coverage vs number of languages (a) and M2 gain over plain max-score by model x benchmark (b). CPU, from cached logits."""
import json, pathlib, sys
import numpy as np, pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "figures"))
from linguarisk.methods import joint as J
import figstyle as fs
import matplotlib.pyplot as plt

CELLS = [("Belebele", "Qwen2.5-3B", "Qwen2.5-3B-Instruct.npz", "qwen3b"), ("Belebele", "Qwen2.5-1.5B", "Qwen2.5-1.5B-Instruct.npz", "qwen1p5b"),
         ("Belebele", "Qwen3-1.7B", "Qwen3-1.7B.npz", "qwen3_1p7b"), ("XNLI", "Qwen2.5-3B", "xnli_Qwen2.5-3B-Instruct.npz", "xnli_qwen3b"),
         ("XNLI", "Qwen2.5-1.5B", "xnli_Qwen2.5-1.5B-Instruct.npz", "xnli_qwen1p5b"), ("XNLI", "Qwen3-1.7B", "xnli_Qwen3-1.7B.npz", "xnli_qwen3_1p7b"),
         ("Belebele", "SmolLM3-3B", "SmolLM3-3B.npz", "smollm3"), ("XNLI", "SmolLM3-3B", "xnli_SmolLM3-3B.npz", "xnli_smollm3")]
CELLS_B = [("Belebele", "Qwen2.5-3B", "qwen3b"), ("Belebele", "Qwen2.5-1.5B", "qwen1p5b"), ("Belebele", "Qwen3-1.7B", "qwen3_1p7b"), ("Belebele", "SmolLM3-3B", "smollm3"),
           ("XNLI", "Qwen2.5-3B", "xnli_qwen3b"), ("XNLI", "Qwen2.5-1.5B", "xnli_qwen1p5b"), ("XNLI", "Qwen3-1.7B", "xnli_qwen3_1p7b"), ("XNLI", "SmolLM3-3B", "xnli_smollm3"),
           ("XNLI fresh", "Qwen2.5-3B", "xnli2_qwen3b"), ("XNLI fresh", "Qwen2.5-1.5B", "xnli2_qwen1p5b"), ("XNLI fresh", "Qwen3-1.7B", "xnli2_qwen3_1p7b")]
ORD_B = ["eng_Latn", "fra_Latn", "hin_Deva", "swh_Latn", "spa_Latn", "zho_Hans", "arb_Arab", "tha_Thai"]
ORD_X = ["en", "fr", "hi", "sw", "es", "zh", "ar", "th"]
Ls = [1, 2, 4, 6, 8]


def cov_curve(lf, bench, reps=200, N=400, alpha=0.10):
    z = np.load(ROOT / "artifacts/logits" / lf); langs = list(z["langs"]); lg = z["logits"].astype(float); y = z["y"]
    sp = ROOT / "data/splits" / ("xnli_v1.json" if bench == "XNLI" else "belebele_v1.json")
    pid = np.array(json.loads(sp.read_text())["pass_id"])
    p = np.exp(lg - lg.max(-1, keepdims=True)); p /= p.sum(-1, keepdims=True)
    s_all = 1 - p[np.arange(len(y)), :, y]; order = ORD_X if bench == "XNLI" else ORD_B; out = []
    for L in Ls:
        s = s_all[:, [langs.index(l) for l in order[:L]]]; r_ = []
        for rep in range(reps):
            ups = np.random.default_rng(rep).permutation(np.unique(pid)); nt = int(round(0.3 * len(ups)))
            te = np.where(np.isin(pid, ups[-nt:]))[0]; lab = []
            for q in ups[:-nt]:
                lab += np.where(pid == q)[0].tolist()
                if len(lab) >= N: break
            lab = np.array(lab[:N]); r_.append(J.simultaneous_cov(s[te], np.minimum(J.per_language(s[lab], alpha), 1)))
        out.append(np.mean(r_))
    return out


fs.apply_style(font_size=9)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw={"width_ratios": [1.1, 1]})
cols = {"Qwen2.5-3B": fs.PALETTE["blue_main"], "Qwen2.5-1.5B": fs.PALETTE["teal"], "Qwen3-1.7B": fs.PALETTE["violet"], "SmolLM3-3B": fs.PALETTE["orange"] if "orange" in fs.PALETTE else "#d9822b"}
a = axs[0]
a.axhline(0.90, color=fs.PALETTE["grey_dark"], ls="--", lw=1)
a.text(8.05, 0.905, "target 0.90", ha="right", va="bottom", fontsize=8, color=fs.PALETTE["grey_dark"])
rows = []
for bench, model, lf, tag in CELLS:
    c = cov_curve(lf, bench); rows.append(dict(bench=bench, model=model, **{f"L{L}": v for L, v in zip(Ls, c)}))
    a.plot(Ls, c, marker="o" if bench == "Belebele" else "s", ms=4, lw=1.6, color=cols[model], ls="-" if bench == "Belebele" else ":", label=f"{model}, {bench}")
a.set_xlabel("Number of languages $L$"); a.set_ylabel("Joint test coverage"); a.set_ylim(0.38, 1.0); a.set_xlim(0.8, 8.2); a.set_xticks(Ls)
a.set_title("Per-language calibration", fontsize=9, loc="left"); a.legend(fontsize=5.8, ncol=2, loc="lower left", frameon=False, columnspacing=0.8, handlelength=1.8)
a.text(-0.2, 1.05, "a", transform=a.transAxes, fontsize=12, fontweight="bold")
b = axs[1]
g9, g2 = [], []
for bench, model, tag in CELLS_B:
    d = pd.read_csv(ROOT / f"artifacts/tables/eb_v2_raw_{tag}_pfix.csv"); d = d[(d.nlang == 8) & (d.N == 400) & (d.alpha == 0.10)].groupby("method")["size"].mean()
    g9.append(100 * (d["B9"] / d["B4"] - 1)); g2.append(100 * (d["M2"] / d["B4"] - 1))
x = np.arange(len(CELLS_B)); b.axhline(0, color=fs.PALETTE["grey_dark"], lw=1)
b.bar(x, g9, color=[cols[c[1]] for c in CELLS_B], edgecolor="none", width=0.7, label="B9 (temperature + joint)")
b.plot(x, g2, "D", ms=3.5, mfc="white", mec=fs.PALETTE["grey_dark"], lw=0, label="M2 (learned scales)")
b.set_xticks(x); b.set_xticklabels(["2.5-3B", "2.5-1.5B", "3-1.7B", "Smol3B", "2.5-3B", "2.5-1.5B", "3-1.7B", "Smol3B", "2.5-3B", "2.5-1.5B", "3-1.7B"], fontsize=5.5, rotation=45, ha="right")
import matplotlib.transforms as mtr
tr = mtr.blended_transform_factory(b.transData, b.transAxes)
for xc, lab in [(1.5, "Belebele"), (5.5, "XNLI"), (9, "XNLI fresh")]:
    b.text(xc, -0.3, lab, ha="center", va="top", fontsize=7.5, transform=tr)
b.set_ylabel("Set size vs plain max-score (%)"); b.set_ylim(-10, 4); b.set_title("Gain over B4 ($L=8$, $N=400$)", fontsize=9, loc="left")
b.legend(fontsize=6, loc="lower right", frameon=False)
b.text(-0.2, 1.05, "b", transform=b.transAxes, fontsize=12, fontweight="bold")
fig.tight_layout()
print([p.name for p in fs.save(fig, ROOT / "figures/fig2_coverage_gain")])
pd.DataFrame(rows).round(3).to_csv(ROOT / "artifacts/tables/fig2_coverage_curves.csv", index=False)
