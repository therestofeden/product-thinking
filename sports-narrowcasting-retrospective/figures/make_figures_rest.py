"""Figures 2 to 6 for the follow-up paper, in the style of fig_h1.py.

Run from the repo root: python3 figures/make_figures_rest.py
Reads the chart CSVs in data/charts, the rights CSV in data/ and the Google Trends
results in data/oos. Only the three advertising bounds in Figure 3 are typed in, because
they exist in no CSV (they come from research/10_h2_adtech_roi.md, with sources noted below).
"""
import json
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "charts") + os.sep
L = os.path.join(ROOT, "data") + os.sep
OUT = os.path.join(ROOT, "figures") + os.sep

blue, grey, ref, dark = "#2b6cb0", "#8a8a8a", "#b0b0b0", "#222"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8.5})


def header(fig, claim, verdict, y1=1.10, y2=1.03):
    fig.text(0.02, y1, claim, fontsize=10, fontweight="bold", color=dark)
    fig.text(0.02, y2, verdict, fontsize=8.8, color="#333")


def source(fig, text, y=-0.06):
    fig.text(0.02, y, text, fontsize=6.8, color="#777")


def save(fig, name):
    fig.savefig(OUT + name + ".png", dpi=170, bbox_inches="tight")
    fig.savefig(OUT + name + ".pdf", bbox_inches="tight")
    plt.close(fig)


def clean(ax, left=True):
    for s in ["top", "right"] + (["left"] if not left else []):
        ax.spines[s].set_visible(False)


# ------------------------------------------------------------------ Figure 2
def fig2():
    s = pd.read_csv(D + "02b_rights_share_summary.csv")

    def tech(league, period):
        r = s[(s.league == league) & (s.period == period) & (s.buyer_type == "tech")]
        return float(r.share_of_listed_spend_pct.iloc[0]) if len(r) else 0.0

    rows = [("NFL", "NFL", "2016", "2026"),
            ("NBA", "NBA", "2016-17", "2025-26"),
            ("MLB", "MLB", "2016", "2026"),
            ("Premier League, UK rights", "Premier League UK", "2016-19", "2025-29")]
    eu = pd.read_csv(D + "europe_streamer_share.csv")
    eu0 = float(eu[eu.period == 2016].streamer_share_pct.iloc[0])
    eu1 = float(eu[eu.period == 2026].streamer_share_pct.iloc[0])
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    n = len(rows) + 1
    rows = rows[:3] + [None] + rows[3:]
    for i, row in enumerate(rows):
        y = n - 1 - i
        if row is None:
            ax.plot([eu0, eu1], [y, y], color=ref, lw=1.6, zorder=1)
            ax.plot(eu0, y, "o", color=grey, ms=7, zorder=3)
            ax.plot(eu1, y, "o", color=blue, ms=7, zorder=3)
            ax.text(-1.2, y + 0.12, "European sports rights, all sports", ha="right", va="center", fontsize=9, color=dark)
            ax.text(-1.2, y - 0.22, "2016 and deals agreed by 2026", ha="right", va="center", fontsize=7, color="#777")
            ax.text(eu1 + 1.2, y + 0.02, f"{eu1:.0f}%", ha="left", va="center", color=blue, fontweight="bold", fontsize=9)
            ax.text(eu1 + 1.2, y - 0.3, "streamers incl. Amazon and DAZN (Ampere)", ha="left", va="center", color="#777", fontsize=7.2)
            continue
        lab, lg, p0, p1 = row
        v0, v1 = tech(lg, p0), tech(lg, p1)
        ax.plot([v0, v1], [y, y], color=ref, lw=1.6, zorder=1)
        ax.plot(v0, y, "o", color=grey, ms=7, zorder=3)
        ax.plot(v1, y, "o", color=blue, ms=7, zorder=3)
        ax.text(-1.2, y + 0.12, lab, ha="right", va="center", fontsize=9, color=dark)
        ax.text(-1.2, y - 0.22, f"{p0.replace('-', '–')} and {p1.replace('-', '–')}", ha="right", va="center",
                fontsize=7, color="#777")
        if v1 > v0 + 3:
            ax.text(v1 + 1.2, y, f"{v1:.0f}%", ha="left", va="center", color=blue, fontweight="bold", fontsize=9)
        else:
            if v1 > v0:
                ax.text(v1 + 1.2, y, f"{v1:.0f}%", ha="left", va="center", color=blue, fontsize=8.5, fontweight="bold")
            else:
                ax.text(3.0, y + 0.02, "0% in both periods", ha="left", va="center", color=blue, fontsize=8.5, fontweight="bold")
    # Premier League: Amazon's small UK package in 2019-25
    pl = tech("Premier League UK", "2019-25")
    ax.plot(pl, 0, "o", mfc="white", mec=grey, ms=6, zorder=4)
    ax.text(3.0, -0.32, f"{pl:.1f}% in 2019–25, Amazon's 20-game package, dropped in 2025",
            ha="left", va="center", fontsize=7.2, color="#777")
    ax.axvline(25, color=ref, lw=0.9, ls="--", zorder=0)
    ax.text(25.4, n - 0.45, "25%", fontsize=7.5, color="#777", va="center")
    ax.text(0, n - 0.45, "0%, first period", fontsize=7.5, color=grey, ha="left", va="center")
    ax.set_xlim(-0.8, 36); ax.set_ylim(-0.6, n - 0.2)
    ax.set_yticks([]); ax.set_xticks([])
    for sp in ["top", "right", "left", "bottom"]:
        ax.spines[sp].set_visible(False)
    ax.plot([], [], "o", color=grey, ms=6, label="first period")
    ax.plot([], [], "o", color=blue, ms=6, label="latest period")
    header(fig, "Second claim: tech giants take the rights",
           "Half right. Tech firms pay a quarter of NFL and NBA rights and streamers 17% of European sports rights; the Premier League's UK rights stayed with broadcasters.")
    fig.text(0.02, 0.985, "Tech and streaming firms' share of rights spend, grey = first period, blue = latest",
             fontsize=8, color="#777")
    source(fig, "US leagues and Premier League: share of listed annual national fees. Tech = Amazon, YouTube, Netflix, Apple, Twitter. Europe: Ampere Analysis. NFL includes Sunday Ticket; Netflix's NFL fees are undisclosed\n"
                "and excluded. Per-partner values are trade estimates. Counting Peacock and Paramount+ as streaming would lift the NFL and NBA to 59% and 62%.",
           y=-0.12)
    save(fig, "fig2_h2_tech_share")


# ------------------------------------------------------------------ Figure 3
def fig3():
    # Typed-in bounds, from research/10_h2_adtech_roi.md (no CSV holds them).
    #  Sunday Ticket: ads under USD 100m a year (Nathanson, Jan 2023) against about USD 2bn reported fee.
    #  Amazon NBA: about USD 280m regular-season ad spend (unnamed industry estimates, MediaPost) against about USD 1.8bn.
    #  Amazon TNF: my illustration: 15 games x 30-50 units x USD 565k average 2024 spot (Sportico), against about USD 1bn.
    st_ads, st_fee = 100, 2000
    nba_ads, nba_fee = 280, 1800
    tnf_lo, tnf_hi, tnf_fee = 15 * 30 * 0.565, 15 * 50 * 0.565, 1000   # USD m
    rows = [("Amazon, Thursday Night Football", 100 * tnf_lo / tnf_fee, 100 * tnf_hi / tnf_fee, "about $1.0bn a year",
             "illustration: 30–50 ad units a game at the 2024 average spot price", True),
            ("Amazon, NBA", 100 * nba_ads / nba_fee, 100 * nba_ads / nba_fee, "about $1.8bn a year",
             "estimated regular-season ad spend, unnamed industry sources", False),
            ("YouTube, NFL Sunday Ticket", 0, 100 * st_ads / st_fee, "about $2.0bn a year",
             "analyst's 2023 estimate, an upper bound", False)]
    fig, ax = plt.subplots(figsize=(7.2, 2.9))
    n = len(rows)
    for i, (lab, lo, hi, fee, note, illus) in enumerate(rows):
        y = n - 1 - i
        if hi - lo < 0.5:
            ax.plot(lo, y, "o", color=blue, ms=9, zorder=3)
            ax.plot([0, lo], [y, y], color=blue, lw=2.2, zorder=2)
            txt = f"{lo:.0f}%"
            xt = lo + 2
        else:
            ax.barh(y, hi - lo, left=lo, height=0.34, color=("white" if illus else blue), edgecolor=blue, lw=1.4,
                    hatch=("////" if illus else None), zorder=3)
            ax.plot([0, lo], [y, y], color=blue, lw=0.8, ls=":", zorder=2)
            txt = f"{lo:.0f}% to {hi:.0f}%" if lo > 0 else f"up to {hi:.0f}%"
            xt = hi + 2
        ax.text(xt, y + 0.02, txt, ha="left", va="center", color=blue, fontweight="bold", fontsize=9)
        ax.text(-1.5, y + 0.12, lab, ha="right", va="center", fontsize=9, color=dark)
        ax.text(-1.5, y - 0.22, f"fee {fee}", ha="right", va="center", fontsize=7, color="#777")
        ax.text(0, y - 0.32, note, ha="left", va="center", fontsize=7, color="#777")
    ax.axvline(100, color=ref, lw=0.9, ls="--")
    ax.text(100, n - 0.38, "100%: ads pay the whole fee", ha="right", va="center", fontsize=7.5, color="#777")
    ax.set_xlim(-1, 101); ax.set_ylim(-0.6, n - 0.15)
    ax.set_yticks([]); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0", "25", "50", "75", "100%"], color="#777")
    ax.tick_params(axis="x", length=0)
    for sp in ["top", "right", "left", "bottom"]:
        ax.spines[sp].set_visible(False)
    header(fig, "Second claim: advertising pays for the rights",
           "No. On every estimate available, advertising covers less than half of the fee.")
    fig.text(0.02, 0.985, "Estimated advertising revenue as a share of the annual rights fee", fontsize=8, color="#777")
    source(fig, "Estimates, not disclosures: Amazon and YouTube publish no sport advertising revenue. Hatched bar is my arithmetic, 15 games, and ignores make-goods\n"
                "and net rates. NBA ad figure covers the regular season only, the fee covers all games. Sources: Sportico (via Awful Announcing), MediaPost, Light Reading.",
           y=-0.12)
    save(fig, "fig3_h2_ads_vs_fees")


# ------------------------------------------------------------------ Figure 4
def fig4():
    p = pd.read_csv(D + "06_piracy_prevalence_independent_sources.csv")
    uk = p[p.country == "UK"].copy()
    ev = pd.read_csv(D + "07_enforcement_timeline_2017_2026.csv", parse_dates=["date"])
    fig, ax = plt.subplots(figsize=(7.2, 3.5))
    xs = uk.survey_year.astype(float).values
    ys = uk.value.astype(float).values
    ci = uk.ci95_pm_pts_naive.astype(float).values
    nb = uk.live_sport_base_n.astype(float).values
    est = [yr == 2021 for yr in uk.survey_year]
    ax.plot(xs, ys, color=ref, lw=1.0, zorder=1)
    for x, y, c, n_, e in zip(xs, ys, ci, nb, est):
        end = x in (2019.0, 2024.0)
        col = blue if end else grey
        ax.errorbar(x, y, yerr=c, color=col, capsize=2.5, lw=1.1, zorder=2)
        ax.plot(x, y, "o", color=col, ms=7, zorder=3)
        ax.text(x, y + c + 1.3, f"{y:.0f}%", ha="center", va="bottom", color=col, fontweight="bold" if end else "normal", fontsize=9)
        ax.text(x, 18.8, f"n = {n_:.0f}{'*' if e else ''}", ha="center", va="center", fontsize=7.2, color="#777")
    ax.text(2023.0, 24, "no 2023 wave", ha="center", va="center", fontsize=7.2, color="#777", bbox=dict(fc="white", ec="none", pad=1))
    # milestones from the enforcement CSV (UK, core events)
    ukev = ev[(ev.jurisdiction == "UK") & (ev.core_for_diagram == "yes")]
    marks = {"2017-03-18": ("First live blocking\norder, Mar 2017", "left"),
             "2023-05-30": ("2023: Flawless operators\nsentenced (May), IPTV\nblocking order (Jul)", "right"),
             "2025-12-27": ("FACT warnings to\nusers, Dec 2025", "right")}
    for _, r in ukev.iterrows():
        k = r.date.strftime("%Y-%m-%d")
        if k not in marks:
            continue
        x = r.date.year + (r.date.dayofyear - 1) / 365.0
        lab, ha = marks[k]
        ax.axvline(x, color=ref, lw=0.9, ls="--", zorder=0)
        ax.text(x + (0.08 if ha == "left" else -0.08), (33.0 if k == "2025-12-27" else 46.2), lab, ha=ha, va="top", fontsize=7.2, color="#666", linespacing=1.15)
    ax.axvline(2023 + 211 / 365.0, color=ref, lw=0.9, ls="--", zorder=0)
    ax.set_xlim(2016.6, 2026.1); ax.set_ylim(17.5, 47)
    ax.set_xticks(range(2017, 2026, 2) if False else [2017, 2019, 2020, 2021, 2022, 2024, 2026])
    ax.set_yticks([20, 30, 40]); ax.set_yticklabels(["", "30%", "40%"], color="#777")
    ax.set_yticks([30, 40]); ax.set_yticklabels(["30%", "40%"], color="#777")
    clean(ax)
    header(fig, "Secondary claim: legal action does not reduce piracy",
           "Unresolved. After seven years of live blocking orders, the UK share was 34% in 2019 and 38% in 2024, with no clear fall.")
    fig.text(0.02, 0.985, "UK live-sport consumers using at least one illegal source, by survey year (naive 95% interval)", fontsize=8, color="#777")
    source(fig, "Source: UK IPO Online Copyright Infringement tracker, waves 9 to 13 (survey, self-report). Whiskers ignore design effects. n = live-sport consumers; * = my estimate of the\n"
                "base. The 2020 wave was fielded in the first lockdown. Milestones: UK court records, Premier League, Cordbusters (FACT date is reported, not verified).",
           y=-0.12)
    save(fig, "fig4_p5_uk_piracy")


# ------------------------------------------------------------------ Figure 5
def fig5():
    g = pd.DataFrame(json.load(open(L + "oos/gap_rows.json")))
    g["t"] = pd.to_datetime(g.w)
    res = json.load(open(L + "oos/oos_results.json"))
    fig, ax = plt.subplots(figsize=(7.2, 3.5))
    ax.axhline(0, color=ref, lw=0.8)
    ax.plot(g.t, g.g, color=grey, lw=1.3, zorder=3)
    sel = (g.t >= "2024-07-14") & (g.t <= "2024-12-01")
    ax.plot(g.t[sel], g.g[sel], color=blue, lw=2.4, zorder=4)
    ev = {"2022": "2022-08-15", "2023": "2023-08-15", "2024": "2024-08-16", "2025": "2025-08-15", "2026": "2026-08-15"}
    lab = {"2022": "Same date,\nno event", "2023": "Same date,\nno event",
           "2024": "DAZN launch,\n€29.99–39.99", "2025": "Ligue 1+,\n€14.99\n(price down)",
           "2026": "Ligue 1+ to\n€19.99\n(up 33%)"}
    top = 0.80
    for yr, d in ev.items():
        t = pd.Timestamp(d)
        e = res[yr]["effect_pct"]
        c = blue if yr == "2024" else grey
        ax.axvline(t, color=ref, lw=0.9, ls="--", zorder=1)
        txt = f"{lab[yr]}\n{e:+.1f}%".replace("-", "−")
        right = False
        ax.text(t + pd.Timedelta(days=(-12 if right else 12)), top, txt, ha=("right" if right else "left"), va="top", fontsize=7.6,
                color=c, fontweight="bold" if yr == "2024" else "normal", linespacing=1.15)
    ax.set_ylim(-0.38, 0.82)
    ax.set_xlim(pd.Timestamp("2021-12-10"), pd.Timestamp("2027-04-10"))
    ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_yticks([-0.2, 0, 0.2, 0.4, 0.6]); ax.set_yticklabels(["−0.2", "0", "+0.2", "+0.4", "+0.6"], color="#777")
    clean(ax)
    header(fig, "Secondary claim: piracy responds to the legal offer",
           "Suggestive only. French piracy searches rose when DAZN launched in 2024, but had started rising before. Later price changes moved little.")
    fig.text(0.02, 0.985, "French searches for 'iptv' relative to eight neighbouring countries (log points, 4-week mean)", fontsize=8, color="#777")
    source(fig, "Each label gives the mean gap in the 12 weeks from mid-August minus the mean in the 26 weeks before. A full-baseline estimate for 2024 is +41%. One search term, one day's Google Trends\n"
                "sample, one country. The rise starts before the launch, and the 2024 launch bundled a price rise, a new subscription and more fragmentation. Controls: DE, PT, ES, AT, CH, NL, GB, BE.",
           y=-0.13)
    save(fig, "fig5_p6_french_iptv")


# ------------------------------------------------------------------ Figure 6
def fig6():
    d = pd.read_csv(L + "rights_real_terms.csv")
    pl = d[d.league == "Premier League"]
    uk0 = pl[(pl.market == "UK live") & (pl.cycle == "2016-19")].real_per_season_bn_2026money.iloc[0]
    uk1 = pl[(pl.market == "UK live") & (pl.cycle == "2025-29")].real_per_season_bn_2026money.iloc[0]
    lo = pl[pl.market.str.startswith("International (low")].real_per_season_bn_2026money.iloc[0]
    hi = pl[pl.market.str.startswith("International (high")].real_per_season_bn_2026money.iloc[0]
    in1 = pl[(pl.market == "International") & (pl.cycle == "2025-28")].real_per_season_bn_2026money.iloc[0]
    mid = (lo + hi) / 2
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    ax.plot([0, 1], [uk0, uk1], color=grey, lw=2.5, marker="o")
    ax.plot([0, 1], [mid, in1], color=blue, lw=2.5, marker="o")
    ax.vlines(0, lo, hi, color=blue, lw=1.4)
    ax.text(-0.06, uk0, f"UK  £{uk0:.2f}bn", ha="right", va="center", color=grey, fontweight="bold")
    ax.text(-0.06, mid, f"Abroad  £{lo:.2f}–{hi:.2f}bn", ha="right", va="center", color=blue)
    ax.text(1.06, uk1, f"£{uk1:.2f}bn  UK ({(uk1/uk0-1)*100:.0f}%)", ha="left", va="center", color=grey, fontweight="bold")
    ax.text(1.06, in1, f"£{in1:.2f}bn  Abroad (+{(in1/hi-1)*100:.0f}% to +{(in1/lo-1)*100:.0f}%)", ha="left", va="center", color=blue, fontweight="bold")
    ax.set_xticks([0, 1], ["2016–19", "2025–29"])
    ax.tick_params(axis="x", length=0)
    ax.set_xlim(-0.95, 2.1); ax.set_ylim(1.0, 2.65)
    ax.set_yticks([])
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    header(fig, "Secondary claim: fans abroad become the growth market",
           "Half right. Overseas rights overtook UK rights, but the league sold them to broadcasters, not as cheap streams of its own.")
    fig.text(0.02, 0.985, "Premier League live rights per season, £bn in 2026 prices", fontsize=8, color="#777")
    source(fig, "The 2016–19 overseas value is a range, £3.1bn at the time of sale to £3.82bn in later reports, so part of the gain is currency. The UK 2025–29 value is a trade estimate\n"
                "(the league's £6.7bn headline includes BBC highlights); overseas 2025–28 is the figure reported to clubs. Source: Premier League, SportBusiness, Inside World Football, Sportingintelligence; ONS CPI.",
           y=-0.12)
    save(fig, "fig6_p7_premier_league")


if __name__ == "__main__":
    fig2(); fig3(); fig4(); fig5(); fig6()
    print("done")
