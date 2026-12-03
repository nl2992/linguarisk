"""Figure 1 (schematic): one item, L translations; per-language thresholds vs a joint threshold with per-language temperature.
Composed by hand with figures/figstyle.py primitives, following the figures4papers Misc schematics (pastel fills, block arrows,
banner row, lettered panels, dashed groupings). The toy matrices are ILLUSTRATIVE; the numbers 0.63 / 0.90 are measured
(Qwen2.5-3B, Belebele, L=8, N=400, alpha 0.10; artifacts/tables/fig2_coverage_curves.csv: per-language 0.625, joint max-score 0.900)."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "figures"))
import figstyle as fs
from figstyle import PALETTE, TINTS

fs.apply_style(font_size=7)
W, H = 6.3, 3.05
fig, ax = fs.canvas(W, H)

# ---- banner row: status quo -> problem -> ours
fs.banner(ax, 0.05, 2.68, 1.95, 0.3, "One item, $L$ translations", tint="grey", fontsize=7.5, dashed=True)
fs.banner(ax, 2.1, 2.68, 2.05, 0.3, "Per-language thresholds miss jointly", tint="red", fontsize=7.5)
fs.banner(ax, 4.25, 2.68, 2.0, 0.3, "Rescale per language, one threshold", tint="blue", fontsize=7.5)
ax.text(0.05, 2.5, "a", fontsize=12, weight="bold", va="top")
ax.text(4.25, 2.5, "b", fontsize=12, weight="bold", va="top")

# ---- panel a: pipeline
langs = ["en", "fr", "hi", "sw"]
y0 = 1.95
for i, l in enumerate(langs):
    fs.box(ax, 0.1, y0 - i * 0.33, 0.5, 0.26, l, tint="grey", fontsize=7)
ax.text(0.35, 0.62, "$\\vdots$", ha="center", va="center", fontsize=9)
ax.text(0.35, 0.40, "$L$ versions", ha="center", va="center", fontsize=6.5, color=PALETTE["grey_dark"])
ax.text(0.35, 2.28, "item", ha="center", va="bottom", fontsize=7.5, weight="bold", color=TINTS["grey"][2])
fs.block_arrow(ax, 0.66, 1.4, 0.88, 1.4, "grey", width=0.1, head=0.22, head_len=0.14)

fs.box(ax, 0.92, 0.95, 0.62, 0.9, "frozen\nLLM\noption\nlogits", tint="teal", fontsize=6.5, title="Model")
fs.block_arrow(ax, 1.58, 1.4, 1.8, 1.4, "teal", width=0.1, head=0.22, head_len=0.14)

fs.box(ax, 1.84, 0.95, 0.58, 0.9, "scores\n$s_l=1-p_l$\n(true option)", tint="yellow", fontsize=6.5, title="Scores")
fs.block_arrow(ax, 2.46, 1.4, 2.68, 1.4, "yellow", width=0.1, head=0.22, head_len=0.14)

# the two blue steps share a dashed "equal labelled budget" group
fs.box(ax, 2.72, 0.62, 1.4, 1.52, "", tint="grey", dashed=True, fill=False, round_=0.1)
ax.text(3.42, 2.16, "same labelled budget", ha="center", va="bottom", fontsize=6.5, style="italic", color=PALETTE["grey_dark"])
fs.box(ax, 2.78, 1.1, 0.62, 0.75, "temperature\n$T_l$ per\nlanguage", tint="blue", fontsize=6.5, title="dev half")
fs.block_arrow(ax, 3.43, 1.48, 3.55, 1.48, "blue", width=0.08, head=0.18, head_len=0.1)
fs.box(ax, 3.58, 1.1, 0.5, 0.75, "one\njoint\nmax-\nscore", tint="blue", fontsize=6.5, title="calibr.")
fs.block_arrow(ax, 3.4, 0.98, 3.4, 0.78, "green", width=0.1, head=0.2, head_len=0.12)  # down to output (inside group)
# output strip below
fs.box(ax, 2.0, 0.08, 2.1, 0.46, "sets in every language;\ntruth in all $L$ sets with prob. $\\geq 1-\\alpha$", tint="green", fontsize=6.5)
ax.text(0.1, 0.2, "no re-training; logits cached", fontsize=6, style="italic", color=PALETTE["grey_dark"], va="center")

# ---- panel b: toy coverage matrices (illustrative)
nrow, ncol, cs = 10, 8, 0.092
def matrix(x0, y0_, misses):
    for r in range(nrow):
        for c in range(ncol):
            miss = (r, c) in misses
            f, e, _ = TINTS["red" if miss else "green"]
            ax.add_patch(fs.FancyBboxPatch((x0 + c * cs, y0_ + (nrow - 1 - r) * cs), cs * 0.88, cs * 0.88,
                                           boxstyle="square,pad=0", fc=f, ec=e, lw=0.5, zorder=2))
# per-language: exactly one miss per language (90%), clustered on 4 items -> 6/10 items fully covered
pl = {(0, 0), (0, 1), (1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)}
jt = {(4, 5)}
mx1, mx2, my = 4.42, 5.42, 1.28
matrix(mx1, my, pl)
matrix(mx2, my, jt)
ax.text(mx1 + 4 * cs, my + nrow * cs + 0.12, "per language", ha="center", fontsize=7, weight="bold", color=TINTS["red"][2])
ax.text(mx2 + 4 * cs, my + nrow * cs + 0.12, "joint", ha="center", fontsize=7, weight="bold", color=TINTS["blue"][2])
ax.text(4.36, my + nrow * cs / 2, "items", rotation=90, ha="center", va="center", fontsize=6.5)
ax.text(mx1 + 4 * cs, my - 0.06, "languages", ha="center", va="top", fontsize=6.5)
ax.text(mx2 + 4 * cs, my - 0.06, "languages", ha="center", va="top", fontsize=6.5)
ax.text(mx1 + 4 * cs, 0.98, "every column 90%\n6 of 10 rows complete", ha="center", va="top", fontsize=6.5, color=TINTS["red"][2])
ax.text(mx2 + 4 * cs, 0.98, "9 of 10 rows\ncomplete", ha="center", va="top", fontsize=6.5, color=TINTS["blue"][2])
ax.text(5.3, 0.3, "measured joint coverage (Qwen2.5-3B, Belebele, $L=8$):\n0.63 per language vs 0.90 joint; target 0.90", ha="center", va="center", fontsize=6.3, color=PALETTE["ink"])
ax.text(6.25, 2.5, "toy grid, illustrative", ha="right", va="top", fontsize=6, style="italic", color=PALETTE["grey_dark"])

print([p.name for p in fs.save(fig, ROOT / "figures/fig1_schematic")])
