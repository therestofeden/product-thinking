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
    header(fig, "Claim tested: the leaders of digital markets stay on top.",
           "Verdict: right. In these four series the leader last changed in 2012. Across all devices Android passed Windows\n"
           "in March 2017, and no leader has changed since.", y1=1.11, y2=1.02)
    source(fig, "Source: StatCounter Global Stats, worldwide, monthly, January 2009 (social media April 2009) to November 2026. A leader change is counted when a\n"
                "new leader holds first place for three months. Nokia combines Symbian and Series 40, which StatCounter separated in April and May 2012.\n"
                "Across all devices, Android passed Windows in March 2017. Google owns three of the four current leaders. The social series counts referrals\n"
                "from social sites to other websites and misses most TikTok use. Shaded band: 2019.")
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
    b.set_title("Difference by half-year, 95% intervals", fontsize=8.6, loc="left", color=dark)
    b.text(list(es.half).index("2023H2"), 0.12, "reference\n= 0", fontsize=6, color="#666", ha="center", va="bottom")
    m_, tr = r["main"], r["with_eu_trend"]
    b.text(0.02, 0.03, f"Pooled, mobile: {m_['b']:+.2f} ({m_['lo']:+.1f} to {m_['hi']:+.1f})\n"
                       f"With EU trend: {tr['b']:+.2f} ({tr['lo']:+.1f} to {tr['hi']:+.1f})\n"
                       f"Placebo, March 2023: {r['placebo_2023_03']['b']:+.2f}",
           transform=b.transAxes, fontsize=6.4, color="#333", va="bottom")
    b.legend(frameon=False, fontsize=6.8, loc="upper right")
    clean(b)
    fig.tight_layout()
    header(fig, "Claim tested: if the default keeps users with Google, a choice screen should move them.",
           "Verdict: not supported. After the 2024 choice screens Google lost less than one point against comparable countries,\n"
           "an estimate the data cannot separate from a decline that began in 2023.", y1=1.13, y2=1.02)
    source(fig, "Source: StatCounter Global Stats, monthly, January 2021 to November 2025; my calculations. EU-27 against eight comparison countries (United\n"
                "Kingdom, Switzerland, United States, Canada, Australia, New Zealand, Singapore, Israel); unweighted country means. Right panel: two-way\n"
                "fixed-effects event study, standard errors clustered by country, 2023 H2 = 0. Appendix A reports placebos, other comparison groups and\n"
                "bootstrap p-values. The series stops in November 2025, before Japan's choice screens and the UK's consultation.", y=-0.08)
    save(fig, "fig2_choice_screens")


# ------------------------------------------------------------------ Figure 3
def fig3():
    chips = pd.read_csv(D + "rq3_epoch_ai_chip_sales_designer_share.csv")
    cloud = pd.read_csv(D + "rq1_cloud_share.csv")
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.6))

    # (a) accelerators
    a = axes[0, 0]
    for name, col, lab in [("Nvidia", dark, "Nvidia"), ("Google", firm["Google"], "Google (TPU)")]:
        s = chips[chips.chip_designer == name].sort_values("y")
        ys, vs = list(s.y), list(s.share_of_new_ai_compute_H100e_pct)
        a.plot(ys[:-1], vs[:-1], color=col, marker="o", ms=3, lw=1.4)
        a.plot(ys[-2:], vs[-2:], color=col, lw=1.2, ls="--")
        a.plot([ys[-1]], [vs[-1]], marker="o", ms=4, mfc="white", mec=col, ls="none")
        a.text(ys[-1] + 0.15, vs[-1], lab, color=col, fontsize=7.1, va="center")
    a.set_ylim(0, 100); a.set_xlim(2021.7, 2027.2)
    a.set_xticks([2022, 2023, 2024, 2025, 2026]); a.set_xticklabels(["2022", "2023", "2024", "2025", "2026*"])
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
            b.bar(i - w / 2, 6, w, color="white", edgecolor=light, hatch="///", lw=0.6)
            b.text(i - w / 2, 7.0, "not in\nrelease", ha="center", fontsize=6, color=grey)
        b.bar(i + w / 2, v26, w, color=dark)
        b.text(i + w / 2, v26 + 0.8, f"{v26:.0f}", ha="center", fontsize=7, color=dark)
    b.set_xticks(range(3)); b.set_xticklabels(["Amazon", "Microsoft", "Google"])
    b.set_ylim(0, 40)
    b.text(2.55, 36, "end of 2019", color=grey, fontsize=7, ha="right")
    b.text(2.55, 32.5, "Q3 2026", color=dark, fontsize=7, ha="right")
    b.set_ylabel("% of cloud infrastructure spending", fontsize=7.2)
    b.set_title("(b) Cloud infrastructure", fontsize=8.4, loc="left", color=dark)
    clean(b)

    # (c) business model APIs, by source. Values from Menlo Ventures reports and the Ramp AI Index.
    c = axes[1, 0]
    rows = [("Menlo, end 2023, use", {"OpenAI": 50, "Anthropic": 12}),
            ("Menlo, 2026, spend", {"OpenAI": 31, "Anthropic": 55, "Google": 9}),
            ("Ramp, May 2026, firms paying", {"OpenAI": 32.3, "Anthropic": 34.4}),
            ("Ramp, Oct 2026, firms paying", {"OpenAI": 40.5, "Anthropic": 44.7}),
            ("Ramp, Nov 2026, token spend", {"OpenAI": 35.2, "Anthropic": 60.7, "Google": 1.7})]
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
    c.set_title("(c) US business use of model APIs, by source", fontsize=8.4, loc="left", color=dark)
    clean(c)

    # (d) consumer assistants: Similarweb share of visits to generative AI websites
    d = axes[1, 1]
    cons = {"OpenAI": ("ChatGPT", 76, 53), "Google": ("Gemini", 8.5, 27.5), "Anthropic": ("Claude", 2, 9)}
    for f_, (lab, v0, v1) in cons.items():
        d.plot([0, 1], [v0, v1], color=firm[f_], marker=mark[f_], ms=4, lw=1.3)
        d.text(1.05, v1, lab, color=firm[f_], fontsize=7.1, va="center")
    d.set_xticks([0, 1]); d.set_xticklabels(["June 2025", "May 2026"])
    d.set_xlim(-0.2, 1.4); d.set_ylim(0, 85)
    d.set_ylabel("% of visits to generative AI sites", fontsize=7.2)
    d.set_title("(d) Consumer assistants, worldwide", fontsize=8.4, loc="left", color=dark)
    clean(d)

    fig.tight_layout()
    header(fig, "Claim tested (2026): AI stays concentrated where increasing returns are strong.",
           "Verdict: partly right. Chips and cloud, costly to leave, stay concentrated though their leaders lost share.\n"
           "Model sales to businesses are concentrated but changed leader, and consumer use is spreading.", y1=1.075, y2=1.015)
    source(fig, "Sources: (a) Epoch AI, AI Chip Sales dataset, downloaded 9 December 2026, H100-equivalent estimates; *2026 includes projected quarters.\n"
                "(b) Synergy Research Group (release of February 2020; Q3 2026 via TechInsights). (c) Menlo Ventures surveys of US enterprises (2024 and\n"
                "2026 reports); Menlo is an investor in Anthropic, and its 2023 figure measures use, its 2026 figure spending. Ramp AI Index, card and bill\n"
                "payments of US businesses, skewed to smaller firms; Google appears only in Ramp's token spend. (d) Similarweb; Gemini's June 2025\n"
                "figure is given as under 9% and plotted at 8.5, its May 2026 figure as 27-28% and plotted at 27.5.\nPanels do not measure the strength of increasing returns directly.",
           y=-0.03)
    save(fig, "fig3_ai_stack")


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("figures written")
