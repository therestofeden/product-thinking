"""Choice-screen comparison extended to November 2026, and a first look at Japan's screens.

Main window in the paper: January 2021 to November 2025 (choice_screens_did.py). This script adds the
twelve months to November 2026, with a wild cluster restricted bootstrap (Webb weights, 4,999 draws,
clusters = countries), and compares Japan with the eight comparison countries after its own screens
took effect in December 2025. Run from the paper folder: python3 scripts/choice_screens_extended.py
Writes data/charts/dma_extended_2026.json.
"""
import json, os
import numpy as np
import choice_screens_did as A

A.END = "2026-11"
dw = A.panel()
d = dw[dw.country.isin(A.EU + A.CONTROL)].dropna(subset=["google_mobile"])
piv = d.pivot(index="country", columns="date", values="google_mobile")
C = list(piv.index)
eu = np.array([c in A.EU for c in C], float)
rng = np.random.default_rng(20261226)
WEBB = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])


def dm(m):
    return m - m.mean(1, keepdims=True) - m.mean(0, keepdims=True) + m.mean()


def prep(x, y, trend):
    x, y = dm(x), dm(y)
    if trend:
        z = dm(np.outer(eu, np.arange(x.shape[1], dtype=float)))
        x = x - (x * z).sum() / (z * z).sum() * z
        y = y - (y * z).sum() / (z * z).sum() * z
    return x, y


def tstat(x, y):
    b = (x * y).sum() / (x * x).sum()
    u = y - b * x
    return b, b / (np.sqrt(((x * u).sum(1) ** 2).sum()) / (x * x).sum())


def wcr(end, trend=False, B=4999):
    k = piv.columns.values <= end
    y0 = piv.values[:, k]
    x0 = np.outer(eu, (piv.columns.values[k] >= A.TREAT).astype(float))
    x, y = prep(x0, y0, trend)
    b, t = tstat(x, y)
    n = sum(abs(tstat(x, prep(x0, y * rng.choice(WEBB, len(C))[:, None], trend)[1])[1]) >= abs(t) for _ in range(B))
    return {"b": round(float(b), 2), "bootstrap_p": round((n + 1) / (B + 1), 3)}


res = {"to_2025_11": wcr("2025-11"), "to_2026_11": wcr("2026-11"), "to_2026_11_with_eu_trend": wcr("2026-11", True)}
for k, f in (("to_2026_11", A.did), ("to_2026_11_with_eu_trend", A.did_trend)):
    r = f(d, "google_mobile")
    res[k].update({"lo": round(r["lo"], 2), "hi": round(r["hi"], 2)})

# Japan against the same eight countries: monthly gap in Google's mobile share
g = dw[dw.country.isin(A.CONTROL)].groupby("date").google_mobile.mean()
gap = dw[dw.country == "JP"].set_index("date").google_mobile - g
t = np.arange(len(gap)); pre = gap.index < "2025-12"
fit = np.polyfit(t[pre], gap[pre], 1)
res["japan"] = {"pre_trend_points_per_year": round(fit[0] * 12, 2),
                "jan_nov_2026_vs_previous_12_months": round(gap["2026-01":].mean() - gap["2024-12":"2025-11"].mean(), 2),
                "jan_nov_2026_vs_pre_trend": round((gap - np.polyval(fit, t))["2026-01":].mean(), 2)}
json.dump(res, open(os.path.join(A.OUT, "dma_extended_2026.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
