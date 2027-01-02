"""Share of new AI computing power by chip designer (Figure 3a), from Epoch AI's AI Chip Sales dataset.

Epoch's file covers Nvidia from 2022, Google from the last quarter of 2022, and AMD, Amazon and Huawei
only from 2024 to the second quarter of 2026. Shares are therefore computed only over the quarters in
which all five designers have estimates (first quarter of 2024 to second quarter of 2026). Computing
them over the whole file makes Nvidia seem to fall from 95% in 2022 and recover in 2026.
Run from the paper folder: python3 scripts/chip_shares.py
Writes data/charts/rq3_epoch_ai_chip_share_common_quarters.csv.
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = pd.read_csv(os.path.join(ROOT, "data", "raw", "epoch_ai_chip_sales_timelines_by_chip.csv"))
e["quarter"] = pd.to_datetime(e["Start date"]).dt.to_period("Q")
e["h100e"] = pd.to_numeric(e["Compute estimate in H100e (median)"], errors="coerce")
q = e.pivot_table(index="quarter", columns="Chip manufacturer", values="h100e", aggfunc="sum")
q = q.dropna(subset=["Nvidia", "Google", "AMD", "Amazon", "Huawei"])
y = q.groupby(q.index.year).sum()
s = (y.div(y.sum(axis=1), axis=0) * 100).round(1)
s.index.name = "year"
s["quarters"] = q.groupby(q.index.year).size()
s.to_csv(os.path.join(ROOT, "data", "charts", "rq3_epoch_ai_chip_share_common_quarters.csv"))
print(s)
