"""Robustness checks for the choice-screen difference-in-differences (scripts/choice_screens_did.py).

Written first by an independent reviewer of the draft and adopted here. Run from the paper folder
after choice_screens_did.py: python3 scripts/choice_screens_robustness.py
Writes data/charts/dma_robustness.json.

1. Reproduce headline numbers from raw data (no writes to data/).
2. Wild cluster restricted (WCR) bootstrap p-values, Rademacher and Webb weights.
3. Randomisation inference: reassign which 8 of the 35 countries are 'controls'.
4. Pre-period-only linear trend, extrapolated (instead of a trend fitted on the whole window).
5. Short-window DiD: Mar 2023-Feb 2024 versus post.
6. Control-group forks: add JP, KR, TR one at a time; add Norway to the treated group.
"""
import os, sys, json, itertools
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import choice_screens_did as A  # functions only; __main__ blocks do not run

OUT = os.path.join(ROOT, "data", "charts")
rng = np.random.default_rng(20261209)

dwide = A.panel()
d = dwide[dwide.country.isin(A.EU + A.CONTROL)].copy()
res = {}

# ---------- 1. reproduction ----------
rep = {}
for y in ["google_mobile", "google_all"]:
    rep[y] = {"main": A.did(d, y), "trend": A.did_trend(d, y), "pre_trend": A.pre_trend(d, y),
              "placebo_2023_03": A.did(d[d.date < A.TREAT], y, treat_date="2023-03"),
              "placebo_2022_03": A.did(d[d.date < A.TREAT], y, treat_date="2022-03")}
res["reproduction"] = rep


# ---------- helpers for bootstrap / RI ----------
def design(x, y, extra_trend=False):
    x = x.dropna(subset=[y]).copy().reset_index(drop=True)
    x["t"] = (x.date.str[:4].astype(int) - 2021) * 12 + x.date.str[5:7].astype(int) - 1
    C = pd.get_dummies(x.country, drop_first=False).astype(float).values
    T = pd.get_dummies(x.date, drop_first=True).astype(float).values
    Z = np.hstack([C, T])
    if extra_trend:
        Z = np.hstack([Z, (x.eu * x.t).values[:, None].astype(float)])
    return x, Z


def resid(Z, v):
    beta, *_ = np.linalg.lstsq(Z, v, rcond=None)
    return v - Z @ beta


def tstat(MD, My, g, G, n, k):
    b = (MD @ My) / (MD @ MD)
    e = My - MD * b
    s = np.bincount(g, weights=MD * e, minlength=G)
    V = (s ** 2).sum() / (MD @ MD) ** 2 * G / (G - 1) * (n - 1) / (n - k)
    return b, b / np.sqrt(V)


def wcr(x, Z, y, D, B=9999, weights="rademacher", b0=0.0):
    g = x.country.astype("category").cat.codes.values
    G = g.max() + 1
    n, k = len(x), Z.shape[1] + 1
    MD = resid(Z, D)
    yv = x[y].values - b0 * D
    My = resid(Z, yv)
    b, t = tstat(MD, My, g, G, n, k)
    # restricted residuals under H0: b=b0 are My (FE only); bootstrap DGP y* = Zgamma + e_r * w_g
    er = My
    # projection for speed: M = I - Z(Z'Z)^-1Z'
    Q, _ = np.linalg.qr(Z)
    tb = np.empty(B)
    for r in range(B):
        if weights == "rademacher":
            w = rng.choice([-1.0, 1.0], size=G)
        else:  # Webb six-point
            w = rng.choice(np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)]), size=G)
        u = er * w[g]
        Mu = u - Q @ (Q.T @ u)
        tb[r] = tstat(MD, Mu, g, G, n, k)[1]
    p = float(np.mean(np.abs(tb) >= abs(t)))
    return {"b": float(b + b0 * 0), "t": float(t), "p_wcr": p, "B": B, "weights": weights}


def ri(x, Z_fe_builder, y, B=5000, trend=False):
    """Randomisation inference: draw 27 'treated' countries out of the 35, re-estimate."""
    countries = sorted(x.country.unique())
    true_eu = set(A.EU)
    def est(treated):
        xx = x.copy()
        xx["eu"] = xx.country.isin(treated).astype(int)
        xx["treat"] = xx.eu * (xx.date >= A.TREAT).astype(int)
        xx2, Z = design(xx, y, extra_trend=trend)
        g = xx2.country.astype("category").cat.codes.values
        MD = resid(Z, xx2.treat.values.astype(float))
        My = resid(Z, xx2[y].values)
        return tstat(MD, My, g, g.max() + 1, len(xx2), Z.shape[1] + 1)
    b_obs, t_obs = est(true_eu)
    bs, ts = [], []
    for r in range(B):
        ctrl = rng.choice(countries, size=8, replace=False)
        treated = set(countries) - set(ctrl)
        b, t = est(treated)
        bs.append(b); ts.append(t)
    bs, ts = np.array(bs), np.array(ts)
    return {"b_obs": float(b_obs), "t_obs": float(t_obs),
            "p_ri_b": float(np.mean(np.abs(bs) >= abs(b_obs))),
            "p_ri_t": float(np.mean(np.abs(ts) >= abs(t_obs))),
            "perm_b_pct": {q: float(np.percentile(bs, q)) for q in (2.5, 5, 50, 95, 97.5)},
            "B": B}


# ---------- 2. WCR bootstrap ----------
boot = {}
for y in ["google_mobile", "google_all"]:
    for trend in (False, True):
        x, Z = design(d, y, extra_trend=trend)
        D = x.treat.values.astype(float)
        key = f"{y}_{'trend' if trend else 'main'}"
        boot[key] = {w: wcr(x, Z, y, D, B=4999, weights=w) for w in ("rademacher", "webb")}
        print("WCR", key, boot[key])
res["wcr_bootstrap"] = boot

# WCR confidence set for the main mobile estimate by test inversion (Webb weights, 999 draws per point)
x, Z = design(d, "google_mobile")
D = x.treat.values.astype(float)
grid = np.round(np.arange(-2.0, 0.81, 0.1), 2)
inv = {float(b0): wcr(x, Z, "google_mobile", D, B=999, weights="webb", b0=b0)["p_wcr"] for b0 in grid}
acc = [b for b, p in inv.items() if p > 0.05]
res["wcr_ci_google_mobile_main"] = {"grid_p": inv, "ci95_approx": [min(acc), max(acc)] if acc else None}
print("WCR CI mobile main", res["wcr_ci_google_mobile_main"]["ci95_approx"])

# ---------- 3. Randomisation inference ----------
ri_out = {}
for y in ["google_mobile", "google_all"]:
    for trend in (False, True):
        key = f"{y}_{'trend' if trend else 'main'}"
        ri_out[key] = ri(d, None, y, B=2000, trend=trend)
        print("RI", key, ri_out[key])
res["randomisation_inference"] = ri_out


# ---------- 4. pre-period-only trend, extrapolated ----------
def pre_only_trend(d, y):
    x = d.dropna(subset=[y]).copy()
    x["t"] = (x.date.str[:4].astype(int) - 2021) * 12 + x.date.str[5:7].astype(int) - 1
    pre = x[x.date < A.TREAT]
    import statsmodels.formula.api as smf
    m = smf.ols(f"{y} ~ C(country) + C(date) + eu:t", data=pre.assign(t=pre.t)).fit()
    slope = m.params["eu:t"]
    # remove EU-specific pre-trend from all periods, then run static DiD
    x[y + "_dt"] = x[y] - slope * x.t * x.eu
    r = A.did(x, y + "_dt")
    r["pre_slope_per_year"] = float(slope * 12)
    return r

res["pre_only_trend_extrapolated"] = {y: pre_only_trend(d, y) for y in ["google_mobile", "google_all"]}
print("pre-only trend", res["pre_only_trend_extrapolated"])

# ---------- 5. short window: 12 months before vs post ----------
sw = d[d.date >= "2023-03"]
res["short_window_2023_03_on"] = {y: A.did(sw, y) for y in ["google_mobile", "google_all"]}
print("short window", res["short_window_2023_03_on"])

# ---------- 6. control-group forks ----------
forks = {}
for extra in [("JP",), ("KR",), ("TR",), ("JP", "KR", "TR")]:
    dd = dwide[dwide.country.isin(A.EU + A.CONTROL + list(extra))]
    forks["+" + "+".join(extra)] = {y: {"main": A.did(dd, y), "trend": A.did_trend(dd, y)} for y in ["google_mobile", "google_all"]}
# Norway as treated (EEA)
no = A.read("search", "mobile", "NO")
if no is not None:
    rows = []
    sa, sm = A.read("search", "all", "NO"), A.read("search", "mobile", "NO")
    for date in sm.index:
        if A.START <= date <= A.END:
            rows.append({"country": "NO", "date": date, "eu": 1, "google_all": sa.loc[date, "Google"],
                         "google_mobile": sm.loc[date, "Google"]})
    dn = pd.concat([d, pd.DataFrame(rows)], ignore_index=True)
    forks["+NO_as_treated"] = {y: {"main": A.did(dn, y), "trend": A.did_trend(dn, y)} for y in ["google_mobile", "google_all"]}
res["control_forks"] = forks
for k, v in forks.items():
    print(k, {y: (round(v[y]["main"]["b"], 2), round(v[y]["main"]["lo"], 2), round(v[y]["main"]["hi"], 2),
                  round(v[y]["trend"]["b"], 2)) for y in v})

# ---------- 7. descriptive: the '96 of every 100' figure ----------
post = d[(d.date >= "2025-01") & (d.date <= "2025-11") & (d.eu == 1)]
cm = post.groupby("country").google_mobile.mean()
res["eu_2025_google_mobile"] = {"unweighted_mean": float(cm.mean()), "median": float(cm.median()),
                                "min": [cm.idxmin(), float(cm.min())], "max": [cm.idxmax(), float(cm.max())]}
print(res["eu_2025_google_mobile"])


# ---------- 8. placebo dates with wild cluster bootstrap, and placebo with an EU trend ----------
def design_at(x, y, treat_date, extra_trend=False):
    x = x.dropna(subset=[y]).copy().reset_index(drop=True)
    x["t"] = (x.date.str[:4].astype(int) - 2021) * 12 + x.date.str[5:7].astype(int) - 1
    x["treat"] = x.eu * (x.date >= treat_date).astype(int)
    Z = np.hstack([pd.get_dummies(x.country).astype(float).values,
                   pd.get_dummies(x.date, drop_first=True).astype(float).values])
    if extra_trend:
        Z = np.hstack([Z, (x.eu * x.t).values[:, None].astype(float)])
    return x, Z

pre = d[d.date < A.TREAT]
plac = {}
for y in ["google_mobile", "google_all"]:
    for pdate in ["2022-03", "2023-03"]:
        x, Z = design_at(pre, y, pdate)
        plac[f"{y}_{pdate}"] = wcr(x, Z, y, x.treat.values.astype(float), B=4999, weights="webb")
    x, Z = design_at(pre, y, "2023-03", extra_trend=True)
    plac[f"{y}_2023-03_with_eu_trend"] = wcr(x, Z, y, x.treat.values.astype(float), B=4999, weights="webb")
res["placebo_wcr"] = plac
print("placebo", plac)

# ---------- 9. drop Czechia (Seznam) from the treated group ----------
dz = d[d.country != "CZ"]
res["drop_CZ"] = {y: {"main": A.did(dz, y), "trend": A.did_trend(dz, y)} for y in ["google_mobile", "google_all"]}

json.dump(res, open(os.path.join(OUT, "dma_robustness.json"), "w"), indent=1, default=float)
print("written")
