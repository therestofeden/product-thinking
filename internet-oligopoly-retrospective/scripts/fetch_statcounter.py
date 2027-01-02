"""Download monthly StatCounter Global Stats series as CSV.

Usage: python3 fetch_statcounter.py
Writes data/raw/statcounter/<stat>_<device>_<region>.csv
StatCounter measures page views on a large network of websites; shares are of page views, not users.
"""
import os, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "raw", "statcounter")
os.makedirs(OUT, exist_ok=True)

STAT = {  # key: (statType_hidden, statType label)
    "browser": ("browser", "Browser"),
    "search": ("search_engine", "Search Engine"),
    "social": ("social_media", "Social Media Stats"),
    "os": ("os_combined", "Operating System"),
}
DEVICE = {"all": ("Desktop & Mobile & Tablet & Console", "desktop+mobile+tablet+console"),
          "mobile": ("Mobile", "mobile"),
          "desktop": ("Desktop", "desktop")}

def url(stat, device, region, start, end):
    sh, sl = STAT[stat]
    dl, dh = DEVICE[device]
    q = {"device": dl, "device_hidden": dh, "multi-device": "true", "statType_hidden": sh,
         "region_hidden": region, "granularity": "monthly", "statType": sl, "region": region,
         "fromInt": start.replace("-", ""), "toInt": end.replace("-", ""),
         "fromMonthYear": start, "toMonthYear": end, "csv": "1"}
    return "https://gs.statcounter.com/chart.php?" + urllib.parse.urlencode(q)

def get(stat, device, region, start, end):
    path = os.path.join(OUT, f"{stat}_{device}_{region}.csv")
    if os.path.exists(path) and os.path.getsize(path) > 200:
        return path
    u = url(stat, device, region, start, end)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(u, timeout=60) as r:
                data = r.read()
            if data.startswith(b'"Date"'):
                open(path, "wb").write(data)
                with open(path + ".url", "w") as f:
                    f.write(u + "\n")
                return path
        except Exception as e:
            print("retry", stat, device, region, e, file=sys.stderr)
        time.sleep(2)
    print("FAILED", stat, device, region, file=sys.stderr)
    return None

if __name__ == "__main__":
    EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE"]
    CONTROL = ["GB","CH","US","CA","AU","NZ","JP","KR","NO","TR","IL","SG"]
    # (a) choice-screen panel, monthly 2021-01 to 2026-11
    for reg in EU + CONTROL:
        for stat, dev in [("browser","mobile"), ("os","mobile"), ("search","mobile"), ("search","all"), ("browser","desktop"), ("search", "desktop")]:
            get(stat, dev, reg, "2021-01", "2026-11")
            time.sleep(0.4)
    # (b) long-run worldwide series 2009-01 to 2026-11
    for stat, dev in [("search","all"), ("browser","all"), ("social","all"), ("os","mobile"), ("os","all")]:
        get(stat, dev, "ww", "2009-01", "2026-11")
    print("done")
