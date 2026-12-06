import os, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, "data", "charts") + os.sep
h = pd.read_csv(C + "h1_2_concentration_vs_fragmentation.csv")
sb = pd.read_csv(C + "04_super_bowl_us_audience_2010_2026.csv")

def hh(series, period):
    return float(h[(h.series == series) & (h.period == period)].value.iloc[0])

pay0, pay1 = hh("US pay-TV households", "2016"), hh("US pay-TV households", "end 2026")
str0, str1 = hh("US streaming households", "2016"), hh("US streaming households", "end 2026")

# Super Bowl: main-feed series up to 2024, totals for 2025-26 from the totals column
cols = sb.columns.tolist()
tot_col = [c for c in cols if "total" in c.lower()]
sb = sb[sb.year >= 2016].copy()
vals = []
for _, r in sb.iterrows():
    v = r["main_broadcast_avg_viewers_m_smw"]
    if pd.isna(v) and tot_col:
        v = r[tot_col[0]]
    vals.append(float(v))
sb["v"] = vals

blue, grey, ref = "#2b6cb0", "#8a8a8a", "#b0b0b0"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8.5})
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw={"width_ratios": [1, 1.5], "wspace": 0.55})

# Left: the pipes
a.plot([0, 1], [pay0, pay1], color=grey, lw=2.2, marker="o")
a.plot([0, 1], [str0, str1], color=blue, lw=2.2, marker="o")
a.text(-0.08, pay0, f"Pay TV {pay0:.0f}m", ha="right", va="center", color=grey)
a.text(-0.08, str0, f"Streaming {str0:.0f}m", ha="right", va="center", color=blue)
a.text(1.08, pay1, f"{pay1:.0f}m", ha="left", va="center", color=grey)
a.text(1.08, str1, f"{str1:.0f}m", ha="left", va="center", color=blue)
a.set_xticks([0, 1], ["2016", "2026"])
a.set_xlim(-0.95, 1.45); a.set_ylim(0, 130); a.set_yticks([])
for s in ["top", "right", "left"]:
    a.spines[s].set_visible(False)
a.set_title("The pipes changed\nUS households, millions", loc="left", fontsize=8.5, color="#333")

# Right: the audience
b.plot(sb.year, sb.v, color=blue, lw=2, marker="o", ms=3.5)
for yr, lab in [(2020.7, "out-of-home\nviewing added"), (2025.7, "new Nielsen\nmethod")]:
    b.axvline(yr, color=ref, lw=0.8, ls="--")
    b.text(yr - 0.1, 92.5, lab, ha="right", va="bottom", fontsize=7, color="#777")
for yr, dy in [(2016, 7), (2021, -13), (2025, 7)]:
    v = float(sb[sb.year == yr].v.iloc[0])
    b.annotate(f"{v:.0f}m", (yr, v), textcoords="offset points", xytext=(0, dy), ha="center", fontsize=8, color=blue)
fig.text(0.02, -0.06, "Households: Ampere Analysis estimates. Super Bowl: Nielsen; 2016–24 main broadcast feed, 2025–26 all feeds including streaming and Spanish-language.", fontsize=6.8, color="#777")
b.set_ylim(90, 135); b.set_xlim(2015.5, 2026.5)
b.set_xticks([2016, 2018, 2020, 2022, 2024, 2026])
b.set_yticks([90, 100, 110, 120, 130])
for s in ["top", "right"]:
    b.spines[s].set_visible(False)
b.set_title("The audience did not split\nSuper Bowl, US viewers (millions)", loc="left", fontsize=8.5, color="#333")

fig.text(0.02, 1.10, "H1  Live sport moves from broadcast to narrowcast", fontsize=10, fontweight="bold", color="#222")
fig.text(0.02, 1.03, "Half right. Delivery moved to the internet; the biggest live audiences got larger, not smaller.", fontsize=8.8, color="#333")
fig.savefig(os.path.join(ROOT, "figures", "fig_h1.png"), dpi=170, bbox_inches="tight")
fig.savefig(os.path.join(ROOT, "figures", "fig_h1.pdf"), bbox_inches="tight")
print(sb[["year", "v"]].to_string(index=False))
