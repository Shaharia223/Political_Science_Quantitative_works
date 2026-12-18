"""
Collage image for the post "Same Data, Three Stories: Correlation and Causation
in Military Spending and Democracy" (politixplume.me).

Panel a: military spending vs. electoral democracy, five South Asian countries.
Panel b: correlation checks (full sample and four robustness checks).
Panel c: average democracy score by spending group.

The numbers below are typed from the results of milex_analysis.py
(World Bank MS.MIL.XPND.GD.ZS matched to V-Dem v16 v2x_polyarchy, 2024,
150 countries). They are not recomputed here.

Run:  python milex_democracy_collage.py
Needs: matplotlib, pandas
Output: milex_democracy_collage.png in the same folder as this script.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(__file__).resolve().parent / "milex_democracy_collage.png"

# ---- Data (from milex_analysis.py results) ----
sa = pd.DataFrame({
    "country": ["Pakistan", "India", "Sri Lanka", "Nepal", "Bangladesh"],
    "spend":   [2.7, 2.2, 1.3, 1.0, 0.9],      # military spending, % of GDP
    "edi":     [0.31, 0.38, 0.68, 0.67, 0.23],  # V-Dem Electoral Democracy Index
})
checks = [
    ["All 150 countries (Pearson)", "\u22120.17", "0.04"],
    ["All 150 countries (Spearman)", "\u22120.18", "0.03"],
    ["Without Ukraine (149)", "\u22120.27", "0.001"],
    ["Without top 5% of spenders", "\u22120.15", "0.08"],
    ["Log of spending, zeros dropped (147)", "\u22120.15", "0.06"],
    ["Sub-Saharan Africa only, Spearman (44)", "\u22120.45", "0.002"],
]
groups = [
    ["Under 1%", "40", "0.56"],
    ["1\u20132%", "58", "0.55"],
    ["2\u20133%", "30", "0.48"],
    ["Over 3%", "22", "0.40"],
]

# ---- Style ----
plt.rcParams.update({
    "font.size": 15, "axes.labelsize": 15, "axes.titlesize": 15,
    "xtick.labelsize": 12, "ytick.labelsize": 12,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "savefig.bbox": "tight",
})
BLUE, GREY, DARK, META = "#1F5FBF", "#9A9A9A", "#222222", "#555555"

fig = plt.figure(figsize=(12, 10.5))
gs = fig.add_gridspec(2, 2, height_ratios=[1.3, 1], width_ratios=[1.35, 1],
                      hspace=0.3, wspace=0.14)
ax = fig.add_subplot(gs[0, :])
tb1 = fig.add_subplot(gs[1, 0])
tb2 = fig.add_subplot(gs[1, 1])

fig.suptitle("Big military spenders tend to have weaker democracies, but the link is weak",
             x=0.06, y=0.985, ha="left", fontsize=19, fontweight="bold")
fig.text(0.06, 0.945,
         "Military spending (% of GDP) and V-Dem Electoral Democracy Index, 150 countries, 2024",
         ha="left", fontsize=13, color=META)


def panel_letter(axis, letter, dx, dy):
    axis.text(dx, dy, letter, transform=axis.transAxes, fontsize=16,
              fontweight="bold", ha="left", va="bottom")


# ---- Panel a: South Asia scatter ----
label_offsets = {  # (x offset, y offset in points, alignment)
    "Pakistan": (-12, 0, "right"), "India": (12, 0, "left"),
    "Sri Lanka": (0, 16, "center"), "Nepal": (-12, 0, "right"),
    "Bangladesh": (-12, 0, "right"),
}
ax.axvline(1.6, color="#888888", ls=(0, (4, 4)), lw=1.2, zorder=1)
ax.text(1.63, 0.79, "World median spending: 1.6% of GDP",
        fontsize=12, color=META, va="top")
for _, r in sa.iterrows():
    is_bd = r.country == "Bangladesh"
    ax.scatter(r.spend, r.edi, s=170 if is_bd else 120,
               color=BLUE if is_bd else GREY, zorder=3, edgecolor="white", lw=1)
    dx, dy, ha = label_offsets[r.country]
    ax.annotate(f"{r.country} ({r.edi:.2f})", (r.spend, r.edi), xytext=(dx, dy),
                textcoords="offset points", ha=ha, va="center", fontsize=13,
                color=BLUE if is_bd else DARK,
                fontweight="bold" if is_bd else "normal")
ax.set_xlim(-0.1, 3.2)
ax.set_ylim(-0.03, 0.85)
ax.set_xticks([0, 1, 2, 3])
ax.set_xticklabels(["0%", "1%", "2%", "3%"])
ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8])
ax.set_xlabel("Military spending, % of GDP")
ax.set_ylabel("Electoral Democracy Index (0 to 1)")
ax.set_title("South Asia: Bangladesh spends the least and scores the lowest")
panel_letter(ax, "a", -0.07, 1.04)


# ---- Panels b and c: tables ----
def draw_table(axis, header, rows, widths, title, letter):
    axis.axis("off")
    t = axis.table(cellText=rows, colLabels=header, colWidths=widths,
                   loc="upper left", cellLoc="left", colLoc="left",
                   bbox=[0, 0.02, 1, 0.93])
    t.auto_set_font_size(False)
    t.set_fontsize(12.5)
    for (i, j), cell in t.get_celld().items():
        cell.set_edgecolor("#BBBBBB")
        cell.visible_edges = "B"
        cell.set_linewidth(0.8)
        cell.PAD = 0.04
        if j > 0:  # numbers right-aligned
            cell._loc = "right"
            cell.get_text().set_ha("right")
        if i == 0:  # header row
            cell.get_text().set_fontweight("bold")
            cell.set_edgecolor("#444444")
            cell.set_linewidth(1.2)
    axis.set_title(title)
    panel_letter(axis, letter, -0.05, 1.0)


draw_table(tb1, ["Version of the test", "r", "p"], checks, [0.72, 0.14, 0.14],
           "Dropping a few countries moves the result", "b")
draw_table(tb2, ["Spending", "Countries", "Avg. score"], groups, [0.36, 0.30, 0.34],
           "Scores fall gently as spending rises", "c")

fig.text(0.06, 0.02,
         "Sources: World Bank WDI, MS.MIL.XPND.GD.ZS (SIPRI); V-Dem v16, v2x_polyarchy.  "
         "r\u00b2 \u2248 0.03 for all 150 countries.  politixplume.me",
         ha="left", fontsize=12, color=META)

fig.savefig(OUT, dpi=150)
plt.close(fig)
print(f"Saved {OUT}")
