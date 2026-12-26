"""Draws the six figures of the paper.

Run from the paper's folder: python3 figures/make_figures.py
Everything is read from data/, except the three advertising estimates in Figure 3,
which are typed in below with their sources.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARTS = os.path.join(ROOT, "data", "charts")
OUT = os.path.join(ROOT, "figures")

BLUE, PALE, GREY, TRACK = "#257de0", "#9dc8f7", "#8f8f8f", "#e9e9e9"
INK, INK2, RULE = "#191919", "#5c5c5c", "#c2c2c2"
WIDTH = 6.3  # inches: the text width of the PDF, so type prints at the size set here

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 9, "text.color": INK, "axes.edgecolor": RULE,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "xtick.major.size": 0, "ytick.major.size": 0, "pdf.fonttype": 42,
})


def figure(height, claim, finding):
    """A figure with the claim it tests (small) and what the evidence says (bold)."""
    lines = finding.count("\n") + 1
    head = 0.36 + 0.21 * lines  # inches
    fig = plt.figure(figsize=(WIDTH, height + head))
    h = height + head
    fig.text(0.0, 1 - 0.03 / h, claim, fontsize=8.8, color=INK2, va="top")
    fig.text(0.0, 1 - 0.23 / h, finding, fontsize=11, fontweight="bold", va="top", linespacing=1.25)
    return fig, 1 - head / h


def bare(ax, keep=("bottom",)):
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(side in keep)


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=200, facecolor="white")
    plt.close(fig)


def fig1():
    h = pd.read_csv(os.path.join(CHARTS, "h1_2_concentration_vs_fragmentation.csv"))
    sb = pd.read_csv(os.path.join(CHARTS, "04_super_bowl_us_audience_2010_2026.csv"))
    sb = sb[sb.year >= 2016]
    aud = sb.set_index("year").total_avg_viewers_p2plus_m_nielsen

    def homes(series, period):
        return float(h[(h.series == series) & (h.period == period)].value.iloc[0])

    fig, top = figure(2.75, "First claim: live sport moves from broadcast to narrowcast",
                      "Half right: homes moved to streaming, but the biggest audience stayed")
    a = fig.add_axes([0.125, 0.09, 0.25, top - 0.20])
    b = fig.add_axes([0.56, 0.09, 0.42, top - 0.20])
    for name, series, colour in (("Pay TV", "US pay-TV households", GREY),
                                 ("Streaming", "US streaming households", BLUE)):
        y = [homes(series, "2016"), homes(series, "end 2026")]
        a.plot([0, 1], y, color=colour, lw=2.2, marker="o", ms=6, clip_on=False)
        a.text(-0.10, y[0], f"{name}\n{y[0]:.0f}m", ha="right", va="center", linespacing=1.2)
        a.text(1.10, y[1], f"{y[1]:.0f}m", ha="left", va="center", fontweight="bold")
    a.set_xticks([0, 1], ["2016", "2026"]); a.set_xlim(-0.05, 1.05)
    a.set_ylim(0, 140); a.set_yticks([]); bare(a)
    fig.text(0.0, top - 0.20 + 0.09 + 0.05 * (top - 0.20), "American homes, millions", color=INK2)

    b.plot(aud.index, aud.values, color=BLUE, lw=2.2, clip_on=False)
    for year, dy in ((2016, 9), (2021, -15), (2026, 9)):
        b.plot(year, aud[year], "o", color=BLUE, ms=6, clip_on=False)
        b.annotate(f"{aud[year]:.0f}m", (year, aud[year]), xytext=(0, dy), textcoords="offset points",
                   ha="center", fontweight="bold")
    b.set_xticks([2016, 2021, 2026]); b.set_xlim(2015.6, 2026.4)
    b.set_ylim(0, 140); b.set_yticks([0, 50, 100]); bare(b)
    b.grid(axis="y", color="#ededed", lw=0.8); b.set_axisbelow(True)
    fig.text(0.51, top - 0.20 + 0.09 + 0.05 * (top - 0.20), "Super Bowl viewers in the US, millions", color=INK2)
    save(fig, "fig1_narrowcasting")


def meters(ax, rows, y0=0.0, step=1.0, height=0.34):
    """Rows of (name, note, low, high, value label): each bar is 100% wide, the blue part is the share."""
    for i, (name, note, lo, hi, label) in enumerate(rows):
        y = y0 - i * step
        ax.barh(y, 100, height=height, color=TRACK, zorder=1)
        ax.barh(y, hi, height=height, color=PALE, zorder=2)
        ax.barh(y, lo, height=height, color=BLUE, zorder=3)
        ax.text(hi + 1.5, y, label, va="center", fontweight="bold", zorder=4)
        ax.text(-2, y + (0.13 if note else 0), name, ha="right", va="center")
        if note:
            ax.text(-2, y - 0.19, note, ha="right", va="center", fontsize=8, color=INK2)


def fig2():
    s = pd.read_csv(os.path.join(CHARTS, "02b_rights_share_summary.csv"))
    eu = pd.read_csv(os.path.join(CHARTS, "europe_streamer_share.csv"))

    def tech(league, period):
        r = s[(s.league == league) & (s.period == period) & (s.buyer_type == "tech")]
        return float(r.share_of_listed_spend_pct.iloc[0]) if len(r) else 0.0

    rows = []
    for name, league, period in (("NBA", "NBA", "2025-26"), ("NFL", "NFL", "2026"), ("MLB", "MLB", "2026"),
                                 ("Premier League, UK", "Premier League UK", "2025-29")):
        v = tech(league, period)
        rows.append((name, "", v, v, f"{v:.0f}%"))
    e = float(eu[eu.period == 2026].streamer_share_pct.iloc[0])

    fig, top = figure(2.85, "Second claim, part one: tech firms buy the rights",
                      "Yes in the NBA and NFL, where tech firms pay a quarter;\nmuch less elsewhere")
    ax = fig.add_axes([0.255, 0.02, 0.735, top - 0.03])
    meters(ax, rows, y0=5.0, step=0.78)
    ax.text(0, 5.52, "Share of each league's rights fees paid by tech firms (0% to 0.1% in 2016)", color=INK2)
    ax.plot([-34.5, 100], [2.02, 2.02], color=RULE, lw=0.8, clip_on=False)
    ax.text(0, 1.60, "All European sports rights: share bought by streamers, DAZN included", color=INK2)
    meters(ax, [("Europe, all sports", "", e, e, f"{e:.0f}%  (under 1% in 2016)")], y0=1.08)
    ax.set_xlim(0, 100); ax.set_ylim(0.72, 5.85); ax.set_xticks([]); ax.set_yticks([]); bare(ax, ())
    for t in ax.texts:
        t.set_clip_on(False)
    save(fig, "fig2_tech_share")


def fig3():
    # US$ millions a year. Thursday Night Football: my arithmetic, 15 games x 30 to 50 thirty-second
    # units x $565,000 (Sportico, average 2024 price) against a reported fee of $1bn. NBA: industry
    # estimates of regular-season advertising (MediaPost, April 2026) against a reported $1.8bn.
    # Sunday Ticket: "under $100m" (Michael Nathanson, January 2023) against a reported $2bn.
    tnf_lo, tnf_hi = 15 * 30 * 0.565 / 1000 * 100, 15 * 50 * 0.565 / 1000 * 100
    nba, ticket = 280 / 1800 * 100, 100 / 2000 * 100
    rows = [("Amazon: Thursday NFL", "$1.0bn a year", tnf_lo, tnf_hi, f"{tnf_lo:.0f}% to {tnf_hi:.0f}%  (my own arithmetic)"),
            ("Amazon: NBA", "$1.8bn a year", nba, nba, f"{nba:.0f}%  (industry estimate)"),
            ("YouTube: Sunday Ticket", "$2.0bn a year", ticket, ticket, f"under {ticket:.0f}%  (analyst's forecast, 2023)")]
    fig, top = figure(1.95, "Second claim, part three: advertising pays for the rights",
                      "No: advertising covers less than half of each fee")
    ax = fig.add_axes([0.285, 0.02, 0.705, top - 0.03])
    meters(ax, rows, y0=2.0, step=0.92, height=0.38)
    ax.text(0, 2.52, "Estimated advertising in the games, as a share of the yearly rights fee", color=INK2)
    ax.set_xlim(0, 100); ax.set_ylim(-0.12, 2.85); ax.set_xticks([]); ax.set_yticks([]); bare(ax, ())
    save(fig, "fig3_ads_vs_fees")


def fig4():
    p = pd.read_csv(os.path.join(CHARTS, "06_piracy_prevalence_independent_sources.csv"))
    uk = p[p.country == "UK"]
    x, y = uk.survey_year.astype(float).values, uk.value.astype(float).values
    ci = uk.ci95_pm_pts_naive.astype(float).values
    fig, top = figure(2.45, "Secondary claim: legal prohibitions rarely work",
                      "Consistent, not proven: UK illegal viewing has not clearly fallen")
    ax = fig.add_axes([0.065, 0.10, 0.92, top - 0.21])
    ax.errorbar(x, y, yerr=ci, color=BLUE, ecolor=PALE, elinewidth=5, capsize=0, lw=2, marker="o", ms=6, zorder=3)
    for xi, yi, c in zip(x, y, ci):
        ax.text(xi, yi + c + 1.8, f"{yi:.0f}%", ha="center", fontweight="bold")
    ax.set_xticks([2019, 2020, 2021, 2022, 2024]); ax.set_xlim(2018.6, 2024.4)
    ax.set_ylim(0, 50); ax.set_yticks([0, 20, 40], ["0", "20", "40%"]); bare(ax)
    ax.grid(axis="y", color="#ededed", lw=0.8); ax.set_axisbelow(True)
    ax.text(-0.062, 1.04, "People in the UK who watch live sport: share using at least one illegal source",
            transform=ax.transAxes, color=INK2)
    save(fig, "fig4_uk_piracy")


def fig5():
    r = json.load(open(os.path.join(ROOT, "data", "oos", "oos_results.json")))
    rows = [("2022", "nothing changed"), ("2023", "nothing changed"), ("2024", "DAZN launch, from €29.99"),
            ("2025", "league's own service, €14.99"), ("2026", "price up to €19.99")]
    fig, top = figure(2.75, "Secondary claim: piracy responds to the legal offer",
                      "Suggestive only: in 2024 France rose more than any other\ncountry, but only just ahead of Spain")
    ax = fig.add_axes([0.40, 0.10, 0.59, top - 0.21])
    for i, (year, event) in enumerate(rows):
        yy = len(rows) - 1 - i
        lo, hi = r[year]["control_range_pct"]
        v = r[year]["effect_pct"]
        ax.barh(yy, hi - lo, left=lo, height=0.30, color="#dcdcdc", zorder=2)
        ax.plot(v, yy, "o", color=BLUE, ms=8, zorder=3)
        ax.annotate(f"{v:+.1f}%".replace("-", "−"), (v, yy), xytext=(0, 8), textcoords="offset points",
                    ha="center", fontweight="bold")
        ax.text(-41, yy, f"{year}: {event}", ha="right", va="center",
                fontweight="bold" if year == "2024" else "normal", clip_on=False)
    ax.axvline(0, color=RULE, lw=1, zorder=1)
    ax.set_xlim(-38, 38); ax.set_ylim(-0.5, len(rows) - 0.25)
    ax.set_xticks([-30, 0, 30], ["−30%", "no change", "+30%"]); ax.set_yticks([]); bare(ax, ())
    ax.plot([0.04], [1.075], "o", color=BLUE, ms=7, transform=ax.transAxes, clip_on=False)
    ax.text(0.07, 1.075, "France", transform=ax.transAxes, va="center", color=INK2)
    ax.add_patch(plt.Rectangle((0.25, 1.055), 0.07, 0.042, transform=ax.transAxes, color="#dcdcdc", clip_on=False))
    ax.text(0.335, 1.075, "range of eight other countries", transform=ax.transAxes, va="center", color=INK2)
    fig.text(0.0, ax.get_position().y1 + 0.075 * ax.get_position().height, "Change in “iptv” searches", va="center", color=INK2)
    save(fig, "fig5_french_searches")


def fig6():
    d = pd.read_csv(os.path.join(ROOT, "data", "rights_real_terms.csv"))
    pl = d[d.league == "Premier League"].set_index(["market", "cycle"]).real_per_season_bn_2026money
    uk = [pl["UK live", "2016-19"], pl["UK live", "2025-29"]]
    lo, hi = pl["International (low: 3.1bn)", "2016-19"], pl["International (high: 3.82bn)", "2016-19"]
    new = pl["International", "2025-28"]
    fig, top = figure(2.35, "Secondary claim: fans abroad are worth serving",
                      "Half right: overseas rights now bring in more than UK rights,\nbut broadcasters buy them, not fans")
    ax = fig.add_axes([0.0, 0.10, 1.0, top - 0.21])
    w = 0.30
    for x0, u, a_lo, a_hi, a_lab in ((0, uk[0], lo, hi, f"£{lo:.1f}–{hi:.1f}bn"), (1, uk[1], new, new, f"£{new:.1f}bn")):
        ax.bar(x0 - 0.16, u, width=w, color=GREY)
        ax.bar(x0 + 0.16, a_hi, width=w, color=PALE)
        ax.bar(x0 + 0.16, a_lo, width=w, color=BLUE)
        ax.text(x0 - 0.16, u + 0.05, f"£{u:.1f}bn", ha="center", va="bottom", fontweight="bold")
        ax.text(x0 + 0.16, a_hi + 0.05, a_lab, ha="center", va="bottom", fontweight="bold")
        ax.text(x0 - 0.16, 0.08, "UK", ha="center", color="white", fontweight="bold")
        ax.text(x0 + 0.16, 0.08, "Abroad", ha="center", color="white", fontweight="bold")
    ax.set_xticks([0, 1], ["2016–19", "2025–29 (abroad: 2025–28)"]); ax.set_yticks([])
    ax.set_xlim(-0.55, 1.55); ax.set_ylim(0, 2.7); bare(ax)
    ax.text(0.0, 1.05, "Premier League live rights, per season, in 2026 prices", transform=ax.transAxes, color=INK2)
    save(fig, "fig6_premier_league")


if __name__ == "__main__":
    for draw in (fig1, fig2, fig3, fig4, fig5, fig6):
        draw()
