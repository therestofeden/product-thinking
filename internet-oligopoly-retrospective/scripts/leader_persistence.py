"""Leader share, concentration and leader changes in five worldwide series, 2009-2026.

Series (StatCounter Global Stats, worldwide, monthly):
  search engines (all platforms, share of search referrals), browsers (all platforms,
  share of page views), mobile operating systems (share of mobile page views), operating
  systems across all devices (share of page views), social media (share of referrals from
  social sites to other websites).

Cleaning:
  - Months in which every category is zero (social media, January to March 2009) are dropped.
  - In April and May 2012 StatCounter split Nokia's Series 40 out of Symbian. Mobile operating
    systems are therefore also analysed with Symbian and Series 40 combined as "Nokia".

A leader change is counted when a new leader holds first place for k consecutive months,
for k = 1, 3 and 6. HHI is computed on the reported categories ("Other" treated as one).
Outputs: data/charts/leaders_monthly.csv, data/charts/leader_spells.csv (k = 3),
data/charts/leader_changes_by_rule.csv, and the 2019 and trailing-12-month averages used in Table 1.
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "statcounter")
OUT = os.path.join(ROOT, "data", "charts")

SERIES = {"Search engines": "search_all_ww.csv", "Browsers": "browser_all_ww.csv",
          "Mobile operating systems": "os_mobile_ww.csv",
          "Mobile operating systems, Nokia combined": "os_mobile_ww.csv",
          "Operating systems, all devices": "os_all_ww.csv",
          "Social media referrals": "social_all_ww.csv"}


def load(name, f):
    d = pd.read_csv(os.path.join(RAW, f))
    d["Date"] = d["Date"].astype(str)
    d = d.sort_values("Date").set_index("Date")
    num = d.apply(pd.to_numeric, errors="coerce").fillna(0)
    num = num[num.sum(axis=1) > 0]
    if name.endswith("Nokia combined"):
        nokia = [c for c in num.columns if c in ("SymbianOS", "Series 40", "Nokia Unknown")]
        num["Nokia"] = num[nokia].sum(axis=1)
        num = num.drop(columns=nokia)
    return num


def spells(lead, k):
    """Leader spells: a change is counted when a new leader holds first place k months running."""
    dates, leaders = list(lead.index), list(lead.values)
    out, cur, start = [], leaders[0], dates[0]
    for i in range(1, len(leaders)):
        if leaders[i] != cur and all(leaders[j] == leaders[i] for j in range(i, min(i + k, len(leaders)))) \
                and i + k <= len(leaders):
            out.append((cur, start, dates[i - 1]))
            cur, start = leaders[i], dates[i]
    out.append((cur, start, dates[-1]))
    return out


rows, spell_rows, rule_rows, table_rows = [], [], [], []
for market, f in SERIES.items():
    d = load(market, f)
    cols = [c for c in d.columns if c.lower() not in ("other", "unknown")]
    lead = d[cols].idxmax(axis=1)
    for date, r in d.iterrows():
        s = r[cols].sort_values(ascending=False)
        rows.append({"market": market, "date": date, "leader": s.index[0], "leader_share": float(s.iloc[0]),
                     "second": s.index[1], "second_share": float(s.iloc[1]), "hhi": float((r ** 2).sum())})
    for k in (1, 3, 6):
        sp = spells(lead, k)
        changes = [(sp[i][0], sp[i + 1][0], sp[i + 1][1]) for i in range(len(sp) - 1)]
        rule_rows.append({"market": market, "rule_months": k, "n_changes": len(changes),
                          "changes": "; ".join(f"{a}->{b} {t}" for a, b, t in changes)})
        if k == 3:
            spell_rows += [{"market": market, "leader": l, "from": a, "to": b} for l, a, b in sp]
    leader_now = lead.iloc[-1]
    y19 = d.loc[[x for x in d.index if x.startswith("2019")], leader_now].mean()
    t12 = d[leader_now].iloc[-12:].mean()
    table_rows.append({"market": market, "leader": leader_now, "avg_2019": round(y19, 1),
                       "avg_dec2025_nov2026": round(t12, 1), "nov_2026": round(float(d[leader_now].iloc[-1]), 1),
                       "first_month": d.index[0], "last_month": d.index[-1]})

pd.DataFrame(rows).to_csv(os.path.join(OUT, "leaders_monthly.csv"), index=False)
pd.DataFrame(spell_rows).to_csv(os.path.join(OUT, "leader_spells.csv"), index=False)
pd.DataFrame(rule_rows).to_csv(os.path.join(OUT, "leader_changes_by_rule.csv"), index=False)
pd.DataFrame(table_rows).to_csv(os.path.join(OUT, "table1_statcounter.csv"), index=False)
print(pd.DataFrame(rule_rows).to_string(index=False))
print(pd.DataFrame(table_rows).to_string(index=False))
