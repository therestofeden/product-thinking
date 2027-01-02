"""Download StatCounter national monthly series, January 2009 to November 2026, for the four markets
with long data: search referrals, browsers, mobile operating systems, social media referrals.

Usage: python3 scripts/fetch_national.py
Writes data/raw/statcounter_national/<stat>_<device>_<region>.csv and the URL beside each file.
Countries: the 27 EU members plus GB, CH, NO, US, CA, AU, NZ, JP, KR, TR, IL, SG (as in the
choice-screen panel) and IN, BR, MX, ID, ZA, AR. Russia is not included.
"""
import os, time
from concurrent.futures import ThreadPoolExecutor
import fetch_statcounter as f

f.OUT = os.path.join(f.ROOT, "data", "raw", "statcounter_national")
os.makedirs(f.OUT, exist_ok=True)
EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE"]
OTHER = ["GB","CH","NO","US","CA","AU","NZ","JP","KR","TR","IL","SG","IN","BR","MX","ID","ZA","AR"]
SERIES = [("search","all"),("search","mobile"),("browser","all"),("os","mobile"),("social","all")]

def one(a):
    s, d, r = a
    p = f.get(s, d, r, "2009-01", "2026-11"); time.sleep(0.3)
    return a, bool(p)

if __name__ == "__main__":
    jobs = [(s, d, r) for r in EU + OTHER for s, d in SERIES]
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(one, jobs))
    print(sum(ok for _, ok in res), "of", len(res)); print([a for a, ok in res if not ok])
