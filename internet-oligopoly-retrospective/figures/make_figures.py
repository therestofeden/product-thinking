"""Figures 1 to 3 for 'Is the Internet an Oligopoly, and Why? A Seven-Year Retrospective Analysis'.

Run from the paper folder: python3 figures/make_figures.py
Reads StatCounter downloads in data/raw/statcounter, the analysis outputs in data/charts
(scripts/leader_persistence.py, scripts/choice_screens_did.py) and the AI-stack series in
data/charts/rq3_*.csv. Figure 3 panels (c) and (d) use the values typed below, with sources.
"""
import json
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "statcounter") + os.sep
D = os.path.join(ROOT, "data", "charts") + os.sep
OUT = os.path.join(ROOT, "figures") + os.sep

blue, grey, light, dark, red = "#2b6cb0", "#6f6f6f", "#a6a6a6", "#222", "#b03a2e"
# one colour per AI firm, equal weight, used only in Figure 3 (c) and (d)
firm = {"OpenAI": "#3b74b0", "Anthropic": "#c8742b", "Google": "#4c9a5a"}
mark = {"OpenAI": "o", "Anthropic": "s", "Google": "D"}
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8.5})


def header(fig, claim, verdict, y1=1.08, y2=1.02):
    fig.text(0.02, y1, claim, fontsize=9.6, fontweight="bold", color=dark)
    fig.text(0.02, y2, verdict, fontsize=8.6, color="#333")


def source(fig, text, y=-0.05):
    fig.text(0.02, y, text, fontsize=6.8, color="#666", va="top")


def save(fig, name):
    fig.savefig(OUT + name + ".png", dpi=170, bbox_inches="tight")
    fig.savefig(OUT + name + ".pdf", bbox_inches="tight")
    plt.close(fig)


def clean(ax):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)


def load(f):
    d = pd.read_csv(RAW + f)
    d["Date"] = d["Date"].astype(str)
    d = d.sort_values("Date").set_index("Date")
    d = d.apply(pd.to_numeric, errors="coerce").fillna(0)
    d = d[d.sum(axis=1) > 0]
    d.index = pd.to_datetime(d.index + "-01")
    return d


# ------------------------------------------------------------------ Figure 1
def fig1():
    mob = load("os_mobile_ww.csv")
    mob["Nokia"] = mob[["SymbianOS", "Series 40", "Nokia Unknown"]].sum(axis=1)
    panels = [
        ("Search engines", load("search_all_ww.csv"), "% of search referrals",
         [("Google", blue, "Google"), ("bing", grey, "Bing"), ("Yahoo!", light, "Yahoo")], None),
        ("Browsers", load("browser_all_ww.csv"), "% of page views",
         [("Chrome", blue, "Chrome"), ("IE", dark, "Internet Explorer"), ("Safari", grey, "Safari"), ("Firefox", light, "Firefox")],
         ("2012-05-01", "Chrome passes\nInternet Explorer,\nMay 2012")),
        ("Mobile operating systems", mob, "% of mobile page views",
         [("Android", blue, "Android"), ("Nokia", dark, "Nokia (Symbian\nand Series 40)"), ("iOS", grey, "iOS")],
         ("2012-08-01", "Android passes\nNokia, Aug 2012")),
        ("Social media", load("social_all_ww.csv"), "% of referrals from social sites",
         [("Facebook", blue, "Facebook"), ("StumbleUpon", dark, "StumbleUpon"), ("Pinterest", grey, "Pinterest"), ("YouTube", light, "YouTube")],
         ("2009-08-01", "Facebook passes\nStumbleUpon,\nAug 2009")),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.2), sharex=True)
    for ax, (title, d, ylab, series, change) in zip(axes.flat, panels):
        t = d.index
        ax.axvspan(pd.Timestamp("2019-01-01"), pd.Timestamp("2019-12-31"), color="#f1e7c6", lw=0)
        for name, col, lab in series:
            ax.plot(t, d[name], color=col, lw=1.6 if col == blue else 1.1)
            if col == dark:
                pos = {"Internet Explorer": ("2010-06-01", 62), "Nokia (Symbian\nand Series 40)": ("2010-03-01", 41),
                       "StumbleUpon": ("2012-01-01", 30)}[lab]
                ax.text(pd.Timestamp(pos[0]), pos[1], lab, color=col, fontsize=6.9, va="bottom")
            else:
                off = {"Yahoo": 0.5, "Bing": 6.0, "YouTube": 4.5, "Pinterest": 1.0, "Firefox": 0.5}.get(lab, 0)
                ax.text(t[-1] + pd.Timedelta(days=60), d[name].iloc[-1] + off, lab, color=col, fontsize=6.9, va="center")
        if change:
            x = pd.Timestamp(change[0])
            ax.axvline(x, color=red, lw=0.8, ls=":")
            soc = title == "Social media"
            ax.text(x + pd.Timedelta(days=80), 97, change[1], color=red, fontsize=6.4, va="top")
        ax.set_title(title, fontsize=8.8, loc="left", color=dark)
        ax.set_ylabel(ylab, fontsize=7.2)
        ax.set_xticks([pd.Timestamp(f"{y}-01-01") for y in (2010, 2014, 2018, 2022, 2026)])
        ax.set_xticklabels(["2010", "2014", "2018", "2022", "2026"])
        ax.set_ylim(0, 100)
        ax.set_yticks([0, 25, 50, 75, 100])
        clean(ax)
    axes[0, 0].text(pd.Timestamp("2019-02-01"), 55, "thesis\nwritten", fontsize=6.8, color="#9a7d2e")
    fig.tight_layout()
    header(fig, "Claim tested: the leaders of digital markets stay first.",
           "Result: worldwide, yes. No leader in these four markets has changed since 2012.", y1=1.11, y2=1.02)
    source(fig, "Source: StatCounter Global Stats, worldwide, monthly, January 2009 (social media April 2009) to November 2026. A leader change is counted when a\n"
                "new leader holds first place for three months. Nokia combines its two phone systems, Symbian and Series 40.\n"
                "Alphabet owns three of the four current leaders: Google, Chrome and Android. The social media series counts\n"
                "clicks from social sites to other websites, not time spent, and misses most use of TikTok. Shaded band: 2019.")
    save(fig, "fig1_leaders")


# ------------------------------------------------------------------ Figure 2
def fig2():
    p = pd.read_csv(D + "dma_panel.csv", dtype={"date": str})
    ctrl = ["GB", "CH", "US", "CA", "AU", "NZ", "SG", "IL"]
    p = p[(p.eu == 1) | (p.country.isin(ctrl))]
    m = p.groupby(["date", "eu"]).google_mobile.mean().unstack()
    t = pd.to_datetime(m.index + "-01")
    es = pd.read_csv(D + "dma_event_google_mobile.csv")
    es_all = pd.read_csv(D + "dma_event_google_all.csv")
    r = json.load(open(D + "dma_did_results.json"))["google_mobile"]

    fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.1), gridspec_kw={"width_ratios": [1.2, 1]})
    a.plot(t, m[1], color=blue, lw=1.6)
    a.plot(t, m[0], color=grey, lw=1.2)
    a.axvline(pd.Timestamp("2024-03-01"), color=red, lw=0.8, ls=":")
    a.text(pd.Timestamp("2024-04-01"), 98.35, "choice screens,\nMarch 2024", color=red, fontsize=6.8, va="top")
    a.text(t[-1] + pd.Timedelta(days=40), m[1].iloc[-1] - 0.1, "EU-27", color=blue, fontsize=7.2, va="center")
    a.text(t[-1] + pd.Timedelta(days=40), m[0].iloc[-1] + 0.15, "comparison\ncountries", color=grey, fontsize=7.2, va="center")
    a.set_ylim(94.5, 98.5)
    a.set_xlim(pd.Timestamp("2020-11-01"), pd.Timestamp("2026-06-01"))
    a.set_xticks([pd.Timestamp(f"{y}-01-01") for y in (2021, 2022, 2023, 2024, 2025)])
    a.set_xticklabels(["2021", "2022", "2023", "2024", "2025"])
    a.set_ylabel("Google, % of mobile search referrals", fontsize=7.5)
    a.set_title("Country averages (axis starts at 94.5)", fontsize=8.6, loc="left", color=dark)
    clean(a)

    x = list(range(len(es)))
    b.axhline(0, color=light, lw=0.8)
    cut = list(es.half).index("2024H1") - 0.5
    b.axvline(cut, color=red, lw=0.8, ls=":")
    b.errorbar([i - 0.13 for i in x], es.b, yerr=[es.b - es.lo, es.hi - es.b], fmt="o", ms=3.2, color=dark, lw=1, capsize=0, label="mobile")
    b.errorbar([i + 0.13 for i in x], es_all.b, yerr=[es_all.b - es_all.lo, es_all.hi - es_all.b], fmt="s", ms=3, color=light, lw=1, capsize=0, label="all devices")
    b.set_xticks(x)
    b.set_xticklabels([f"H{h[-1]}\n{h[:4]}" if h.endswith("1") else f"H{h[-1]}" for h in es.half], fontsize=6.3)
    b.set_ylabel("EU minus comparison, points", fontsize=7.5)
    b.set_title("EU minus the others, by half-year", fontsize=8.6, loc="left", color=dark)
    b.text(list(es.half).index("2023H2") + 0.3, -0.12, "reference = 0", fontsize=6, color="#666", ha="right", va="top")
    m_, tr = r["main"], r["with_eu_trend"]
    b.text(0.02, 0.03, f"After March 2024, mobile: {m_['b']:+.2f}\n"
                       f"allowing for earlier drift: {tr['b']:+.2f}\n"
                       f"false start in March 2023: {r['placebo_2023_03']['b']:+.2f}",
           transform=b.transAxes, fontsize=6.0, color="#333", va="bottom")
    b.set_ylim(-2.6, 2.2)
    b.legend(frameon=False, fontsize=6.8, loc="upper left", ncol=2, columnspacing=1.0, handletextpad=0.3)
    clean(b)
    fig.tight_layout()
    header(fig, "Claim tested: if the default keeps users with Google, a choice screen should move them.",
           "Result: the data do not show that the screens moved users. Google's share fell slightly more in the EU than in\n"
           "comparable countries, but that gap had begun to open in 2023, before the screens.", y1=1.13, y2=1.02)
    source(fig, "Source: StatCounter Global Stats, monthly, January 2021 to November 2025; my calculations. EU-27 against eight comparison countries (United\n"
                "Kingdom, Switzerland, United States, Canada, Australia, New Zealand, Singapore, Israel); unweighted country means. Right panel: the gap in\n"
                "each half-year (H1, H2) relative to the second half of 2023. Vertical lines are 95% intervals: where one crosses zero, the gap may be nil.\n"
                "Extending the series to November 2026 gives -0.95 points, and -0.15 allowing for the earlier drift. Appendix A gives the method.", y=-0.08)
    save(fig, "fig2_choice_screens")


# ------------------------------------------------------------------ Figure 3
def fig3():
    chips = pd.read_csv(D + "rq3_epoch_ai_chip_share_common_quarters.csv")
    cloud = pd.read_csv(D + "rq1_cloud_share.csv")
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.6))

    # (a) accelerators
    a = axes[0, 0]
    for name, col, lab in [("Nvidia", dark, "Nvidia"), ("Google", firm["Google"], "Google (own chips)")]:
        a.plot([0, 1, 2], list(chips[name]), color=col, marker="o", ms=3.5, lw=1.4)
        a.text(2.12, list(chips[name])[-1], lab, color=col, fontsize=7.1, va="center")
    a.set_ylim(0, 100); a.set_xlim(-0.2, 3.4)
    a.set_xticks([0, 1, 2]); a.set_xticklabels(["2024", "2025", "Jan-Jun\n2026"])
    a.set_ylabel("% of new AI computing power", fontsize=7.2)
    a.set_title("(a) AI chips, by designer", fontsize=8.4, loc="left", color=dark)
    clean(a)

    # (b) cloud
    b = axes[0, 1]
    q19 = cloud[cloud.period == "Q4 2019"].set_index("provider").share_pct
    q26 = cloud[cloud.period == "Q3 2026"].set_index("provider").share_pct
    w = 0.36
    for i, (pname, lab) in enumerate([("Amazon (AWS)", "Amazon"), ("Microsoft", "Microsoft"), ("Google", "Google")]):
        v19, v26 = q19.get(pname), q26.get(pname)
        if pd.notna(v19):
            b.bar(i - w / 2, v19, w, color=light)
            b.text(i - w / 2, v19 + 0.8, f"{v19:.0f}", ha="center", fontsize=7, color=grey)
        else:
            b.text(i - w / 2, 0.8, "2019\nn/a", ha="center", fontsize=6, color=grey)
        b.bar(i + w / 2, v26, w, color=dark)
        b.text(i + w / 2, v26 + 0.8, f"{v26:.0f}", ha="center", fontsize=7, color=dark)
    b.set_xticks(range(3)); b.set_xticklabels(["Amazon", "Microsoft", "Google"])
    b.set_ylim(0, 40)
    b.text(2.55, 36, "\u25a0 end of 2019", color=grey, fontsize=7, ha="right")
    b.text(2.55, 32.5, "\u25a0 July to Sept 2026", color=dark, fontsize=7, ha="right")
    b.set_ylabel("% of cloud infrastructure spending", fontsize=7.2)
    b.set_title("(b) Cloud infrastructure", fontsize=8.4, loc="left", color=dark)
    clean(b)

    # (c) business model APIs, by source. Values from Menlo Ventures reports and the Ramp AI Index.
    c = axes[1, 0]
    rows = [("Menlo, end 2023, use", {"OpenAI": 50, "Anthropic": 12}),
            ("Menlo, mid-2025, use", {"OpenAI": 25, "Anthropic": 32, "Google": 20}),
            ("Menlo, 2026, spend", {"OpenAI": 31, "Anthropic": 55, "Google": 9}),
            ("Ramp, May 2026, firms paying", {"OpenAI": 32.3, "Anthropic": 34.4}),
            ("Ramp, Nov 2026, firms paying", {"OpenAI": 40.6, "Anthropic": 45.6}),
            ("Ramp, Dec 2026, token spend", {"OpenAI": 38.8, "Anthropic": 56.5, "Google": 2.3})]
    for i, (lab, vals) in enumerate(rows):
        c.axhline(i, color="#eeeeee", lw=0.8, zorder=0)
        for f_, v in vals.items():
            c.scatter([v], [i], color=firm[f_], marker=mark[f_], s=24, zorder=3)
    c.set_yticks(range(len(rows))); c.set_yticklabels([r_[0] for r_ in rows], fontsize=6.8)
    c.set_ylim(len(rows) - 0.4, -1.3); c.set_xlim(0, 70)
    for j, f_ in enumerate(["OpenAI", "Anthropic", "Google"]):
        c.scatter([3 + j * 22], [-0.9], color=firm[f_], marker=mark[f_], s=20)
        c.text(5.5 + j * 22, -0.9, f_, fontsize=6.8, va="center", color="#333")
    c.set_xlabel("%", fontsize=7.2)
    c.set_title("(c) US business use of AI models, by source", fontsize=8.4, loc="left", color=dark)
    clean(c)

    # (d) consumer assistants: Similarweb share of visits to generative AI websites
    d = axes[1, 1]
    cons = {"OpenAI": ("ChatGPT", 76, 53, 55.6), "Google": ("Gemini", 8.5, 27.5, 23.6), "Anthropic": ("Claude", 2, 9, 13.2)}
    for f_, (lab, v0, v1, v2) in cons.items():
        d.plot([0, 11, 17], [v0, v1, v2], color=firm[f_], marker=mark[f_], ms=4, lw=1.3)
        d.text(18, v2, lab, color=firm[f_], fontsize=7.1, va="center")
    d.set_xticks([0, 11, 17]); d.set_xticklabels(["June\n2025", "May\n2026", "Nov\n2026"])
    d.set_xlim(-2, 24); d.set_ylim(0, 85)
    d.set_ylabel("% of visits to AI assistant websites", fontsize=7.2)
    d.set_title("(d) Consumer assistants, worldwide", fontsize=8.4, loc="left", color=dark)
    clean(d)

    fig.tight_layout()
    header(fig, "Claim examined: high barriers to entry and wide use keep AI markets concentrated.",
           "Result: every layer is concentrated, but the leads differ. Chips and cloud kept their leaders. Models sold to\n"
           "businesses changed leader, and the consumer leader lost share.", y1=1.075, y2=1.015)
    source(fig, "Sources: (a) Epoch AI, AI Chip Sales dataset, downloaded 9 December 2026, over the quarters that cover all main designers.\n"
                "(b) Synergy Research Group (release of February 2020; Q3 2026 via TechInsights). (c) Menlo Ventures surveys of US enterprises (2024, 2025\n"
                "and 2026 reports); Menlo is an investor in Anthropic. Ramp AI Index, card and bill payments of US businesses, skewed to smaller firms;\n"
                "token spend is for the week to 18 December 2026. The rows measure different things; a missing marker means no figure.\n"
                " (d) Similarweb; Gemini's June 2025 figure is given as under 9% and plotted at 8.5, its May 2026 figure as 27-28% and\n"
                "plotted at 27.5. November 2026 as reported by OfficeChai. No panel measures the strength of increasing returns.",
           y=-0.03)
    save(fig, "fig3_ai_stack")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("figures written")
