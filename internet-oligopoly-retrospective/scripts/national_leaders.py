"""National leaders in search, browsers, mobile operating systems and messaging (Table 2).

Search, browsers, mobile systems: StatCounter monthly series for 45 countries, January 2009 to
November 2026 (scripts/fetch_national.py). Leader = largest average share in the twelve months to
November 2026. A change of leader is counted when a new leader holds first place for three months
running, from January 2018 (changes_since_2018). leader_2018 is the largest average share in 2018, so
that these rows can be compared with messaging, which has two survey years. Nokia's systems are combined, as in leader_persistence.py.
Messaging: weekly use for any purpose, Reuters Institute Digital News Report 2018 and 2026
(data/charts/messaging_leaders_dnr_2018_2026.csv, typed from the country pages). A tie in 2018 is
not counted as a change.
Russia is not included. Writes data/charts/national_leaders.csv and prints Table 2.
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "statcounter_national")
OUT = os.path.join(ROOT, "data", "charts")
EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE"]
OTHER = ["GB","CH","NO","US","CA","AU","NZ","JP","KR","TR","IL","SG","IN","BR","MX","ID","ZA","AR"]
SINCE = "2018-01"


def load(stat, dev, reg):
    d = pd.read_csv(os.path.join(RAW, f"{stat}_{dev}_{reg}.csv"))
    d["Date"] = d["Date"].astype(str)
    d = d.set_index("Date").apply(pd.to_numeric, errors="coerce").fillna(0)
    nokia = [c for c in d.columns if c in ("SymbianOS", "Series 40", "Nokia Unknown")]
    if nokia:
        d["Nokia"] = d[nokia].sum(axis=1)
        d = d.drop(columns=nokia)
    return d.drop(columns=[c for c in d.columns if c.lower() in ("other", "unknown")])


def changes(d, k=3):
    d = d[d.sum(axis=1) > 50]
    lead = list(d.idxmax(axis=1)); dates = list(d.index)
    cur, out, i = lead[0], [], 1
    while i < len(lead):
        if lead[i] != cur and i + k <= len(lead) and all(x == lead[i] for x in lead[i:i + k]):
            cur = lead[i]; out.append((dates[i], cur))
        i += 1
    return out


rows = []
for stat, dev in [("search", "all"), ("search", "mobile"), ("browser", "all"), ("os", "mobile"), ("social", "all")]:
    for reg in EU + OTHER:
        d = load(stat, dev, reg)
        last = d.loc["2025-12":"2026-11"].mean().sort_values(ascending=False)
        first = d.loc["2018-01":"2018-12"].mean().sort_values(ascending=False)
        ch = [c for c in changes(d) if c[0] >= SINCE]
        rows.append({"market": f"{stat}_{dev}", "country": reg, "leader": last.index[0], "share": round(last.iloc[0], 1),
                     "leader_2018": first.index[0], "second": last.index[1], "second_share": round(last.iloc[1], 1),
                     "changes_since_2018": len(ch), "detail": "; ".join(f"{a} {b}" for a, b in ch)})
t = pd.DataFrame(rows)
t.to_csv(os.path.join(OUT, "national_leaders.csv"), index=False)
for m, g in t.groupby("market", sort=False):
    print(m, len(g), g.leader.value_counts().to_dict(), "median share", round(g.share.median(), 1),
          "range", g.share.min(), g.share.max(), "countries with a change since 2018:", (g.changes_since_2018 > 0).sum(),
          "different leader in 2018:", [f"{r.country} {r.leader_2018}" for r in g[g.leader != g.leader_2018].itertuples()])

m = pd.read_csv(os.path.join(OUT, "messaging_leaders_dnr_2018_2026.csv"))
c = m[m.comparable == "yes"]
tie = c.app_2018.str.contains("/")
moved = (~tie) & (c.app_2018 != c.app_2026)
meta = lambda s: s.str.contains("WhatsApp|Messenger")
print("messaging", len(c), c.app_2026.value_counts().to_dict(), "median share", c.share_2026.median(),
      "range", c.share_2026.min(), c.share_2026.max(), "changed", moved.sum(), "ties ended", tie.sum())
print("  changed:", "; ".join(f"{r.country}: {r.app_2018} to {r.app_2026}" for r in c[moved].itertuples()))
w = c[c.app_2018 == "WhatsApp"]; print("  WhatsApp led in 2018:", len(w), "still leads:", (w.app_2026 == "WhatsApp").sum())
g = c[c.app_2018 == "Messenger"]; print("  Messenger led in 2018:", len(g), "still leads:", (g.app_2026 == "Messenger").sum())
print("  led by a Meta app: 2018", meta(c.app_2018).sum(), "2026", meta(c.app_2026).sum())
