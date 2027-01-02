"""Difference-in-differences: EU DMA choice screens (March 2024) on browser and search shares.

Treated: the 27 EU member states. Main controls: high-income countries outside the EU where no
choice screen was mandated in the window and Google faces no strong local search rival:
GB, CH, US, CA, AU, NZ, SG, IL. Japan, South Korea and Turkey are excluded from the main
comparison because local rivals (Yahoo Japan, Naver, Yandex) moved their search shares for
reasons of their own (Google fell from about 80% to under 50% in Korea and Turkey over
2021-2025); results with them included are reported as a robustness check.
Norway is excluded (EEA: Google applied some DMA changes EEA-wide).
Window: 2021-01 to 2025-11. Japan's own choice screens began in December 2025 and the UK
consulted on search choice screens in 2026, so the window stops before both.

Outcomes (StatCounter page-view shares, mobile unless noted):
  nonsafari_ios : share of iOS mobile page views not made in Safari = 100 * (1 - Safari / iOS)
                  (Safari runs only on Apple devices; this is a proxy, see paper.)
  safari_mobile : Safari share of all mobile page views
  google_all    : Google share of search referrals, all platforms
  google_mobile : Google share of search referrals, mobile
  google_desktop: Google share of search referrals, desktop

Model: y_ct = a_c + g_t + b * EU_c * Post_t, Post_t = 1 from 2024-03.
Standard errors clustered by country. Also: event study by half-year, placebo dates,
leave-one-control-out, and dropping the three smallest EU states.
"""
import os, json
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "statcounter")
OUT = os.path.join(ROOT, "data", "charts")

EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT",
      "LU","MT","NL","PL","PT","RO","SK","SI","ES","SE"]
CONTROL = ["GB","CH","US","CA","AU","NZ","SG","IL"]
CONTROL_WIDE = CONTROL + ["JP","KR","TR"]
START, END, TREAT = "2021-01", "2025-11", "2024-03"


def read(stat, dev, reg):
    p = os.path.join(RAW, f"{stat}_{dev}_{reg}.csv")
    if not os.path.exists(p):
        return None
    d = pd.read_csv(p)
    d["Date"] = d["Date"].astype(str)
    return d.set_index("Date")


def panel():
    rows = []
    for reg in EU + CONTROL_WIDE:
        b, o = read("browser", "mobile", reg), read("os", "mobile", reg)
        sa, sm, sd = read("search", "all", reg), read("search", "mobile", reg), read("search", "desktop", reg)
        if b is None or o is None or sa is None:
            print("missing", reg)
            continue
        for date in b.index:
            if not (START <= date <= END):
                continue
            ios = o.loc[date, "iOS"] if date in o.index else np.nan
            saf = b.loc[date, "Safari"] if "Safari" in b.columns else np.nan
            row = {"country": reg, "date": date, "eu": int(reg in EU),
                   "ios_share": ios, "safari_mobile": saf,
                   "nonsafari_ios": 100 * (1 - saf / ios) if ios and ios > 5 else np.nan,
                   "google_all": sa.loc[date, "Google"] if date in sa.index else np.nan,
                   "google_mobile": sm.loc[date, "Google"] if sm is not None and date in sm.index else np.nan,
                   "google_desktop": sd.loc[date, "Google"] if sd is not None and date in sd.index else np.nan}
            rows.append(row)
    d = pd.DataFrame(rows)
    d["post"] = (d.date >= TREAT).astype(int)
    d["treat"] = d.eu * d.post
    return d


def did(d, y, treat_date=TREAT, drop=()):
    x = d[~d.country.isin(drop)].dropna(subset=[y]).copy()
    x["treat"] = x.eu * (x.date >= treat_date).astype(int)
    m = smf.ols(f"{y} ~ treat + C(country) + C(date)", data=x).fit(
        cov_type="cluster", cov_kwds={"groups": x.country.astype("category").cat.codes})
    return {"b": float(m.params["treat"]), "se": float(m.bse["treat"]),
            "lo": float(m.conf_int().loc["treat", 0]), "hi": float(m.conf_int().loc["treat", 1]),
            "n_obs": int(m.nobs), "n_countries": int(x.country.nunique())}


def event_study(d, y):
    """Half-year event study, reference period = 2023H2 (last full half-year before March 2024)."""
    x = d.dropna(subset=[y]).copy()
    yr = x.date.str[:4].astype(int)
    h = np.where(x.date.str[5:7].astype(int) <= 6, 1, 2)
    x["half"] = yr.astype(str) + "H" + pd.Series(h, index=x.index).astype(str)
    # March-June 2024 falls in 2024H1: label it as the first treated half-year
    halves = sorted(x.half.unique())
    ref = "2023H2"
    for hh in halves:
        if hh != ref:
            x["eu_" + hh] = ((x.half == hh) & (x.eu == 1)).astype(int)
    terms = " + ".join("eu_" + hh for hh in halves if hh != ref)
    m = smf.ols(f"{y} ~ {terms} + C(country) + C(date)", data=x).fit(
        cov_type="cluster", cov_kwds={"groups": x.country.astype("category").cat.codes})
    out = []
    for hh in halves:
        if hh == ref:
            out.append({"half": hh, "b": 0.0, "lo": 0.0, "hi": 0.0})
        else:
            ci = m.conf_int().loc["eu_" + hh]
            out.append({"half": hh, "b": float(m.params["eu_" + hh]), "lo": float(ci[0]), "hi": float(ci[1])})
    return pd.DataFrame(out)


if __name__ == "__main__":
    dwide = panel()
    dwide.to_csv(os.path.join(OUT, "dma_panel.csv"), index=False)
    d = dwide[dwide.country.isin(EU + CONTROL)].copy()
    print("countries:", d.country.nunique(), "EU:", d[d.eu == 1].country.nunique(),
          "control:", d[d.eu == 0].country.nunique(), "months:", d.date.nunique())
    res = {}
    outcomes = ["nonsafari_ios", "safari_mobile", "ios_share", "google_all", "google_mobile", "google_desktop"]
    for y in outcomes:
        r = {"main": did(d, y)}
        r["drop_small_eu"] = did(d, y, drop=("CY", "LU", "MT"))
        r["wide_controls_incl_JP_KR_TR"] = did(dwide, y)
        r["placebo_2022_03"] = did(d[d.date < TREAT], y, treat_date="2022-03")
        r["placebo_2023_03"] = did(d[d.date < TREAT], y, treat_date="2023-03")
        loo = [did(d, y, drop=(c,))["b"] for c in CONTROL]
        r["leave_one_control_out_range"] = [min(loo), max(loo)]
        # pre-period means
        pre = d[(d.date >= "2023-03") & (d.date < TREAT)]
        post = d[(d.date >= "2025-01") & (d.date <= END)]
        r["means"] = {"eu_pre": float(pre[pre.eu == 1][y].mean()), "ctrl_pre": float(pre[pre.eu == 0][y].mean()),
                      "eu_2025": float(post[post.eu == 1][y].mean()), "ctrl_2025": float(post[post.eu == 0][y].mean())}
        res[y] = r
        es = event_study(d, y)
        es.to_csv(os.path.join(OUT, f"dma_event_{y}.csv"), index=False)
    # group means by month for plotting
    g = d.groupby(["date", "eu"])[outcomes].mean().reset_index()
    g.to_csv(os.path.join(OUT, "dma_group_means.csv"), index=False)
    json.dump(res, open(os.path.join(OUT, "dma_did_results.json"), "w"), indent=1)
    for y in outcomes:
        r = res[y]
        print(f"{y:15s} b={r['main']['b']:+.2f} [{r['main']['lo']:+.2f},{r['main']['hi']:+.2f}]  "
              f"dropsmall={r['drop_small_eu']['b']:+.2f} wide={r['wide_controls_incl_JP_KR_TR']['b']:+.2f}  placebo22={r['placebo_2022_03']['b']:+.2f} "
              f"placebo23={r['placebo_2023_03']['b']:+.2f}  LOO={r['leave_one_control_out_range'][0]:+.2f}..{r['leave_one_control_out_range'][1]:+.2f}  "
              f"means={ {k: round(v,1) for k,v in r['means'].items()} }")


def did_trend(d, y):
    """DiD allowing a separate linear trend for the EU group (estimated on the whole window)."""
    x = d.dropna(subset=[y]).copy()
    x["t"] = (x.date.str[:4].astype(int) - 2021) * 12 + x.date.str[5:7].astype(int) - 1
    x["eu_t"] = x.eu * x.t
    x["treat"] = x.eu * (x.date >= TREAT).astype(int)
    m = smf.ols(f"{y} ~ treat + eu_t + C(country) + C(date)", data=x).fit(
        cov_type="cluster", cov_kwds={"groups": x.country.astype("category").cat.codes})
    ci = m.conf_int().loc["treat"]
    return {"b": float(m.params["treat"]), "lo": float(ci[0]), "hi": float(ci[1]),
            "eu_trend_per_year": float(m.params["eu_t"] * 12)}


def pre_trend(d, y):
    """Slope of the EU-minus-control gap before March 2024, in points per year."""
    x = d[(d.date < TREAT)].dropna(subset=[y]).copy()
    x["t"] = (x.date.str[:4].astype(int) - 2021) * 12 + x.date.str[5:7].astype(int) - 1
    x["eu_t"] = x.eu * x.t
    m = smf.ols(f"{y} ~ eu_t + C(country) + C(date)", data=x).fit(
        cov_type="cluster", cov_kwds={"groups": x.country.astype("category").cat.codes})
    ci = m.conf_int().loc["eu_t"]
    return {"slope_per_year": float(m.params["eu_t"] * 12), "lo": float(ci[0] * 12), "hi": float(ci[1] * 12)}


if __name__ == "__main__":
    res = json.load(open(os.path.join(OUT, "dma_did_results.json")))
    for y in ["google_all", "google_mobile", "google_desktop", "nonsafari_ios"]:
        res[y]["with_eu_trend"] = did_trend(d, y)
        res[y]["pre_trend"] = pre_trend(d, y)
        print(y, "trend-adjusted:", {k: round(v, 2) for k, v in res[y]["with_eu_trend"].items()},
              "pre-trend:", {k: round(v, 2) for k, v in res[y]["pre_trend"].items()})
    json.dump(res, open(os.path.join(OUT, "dma_did_results.json"), "w"), indent=1)
