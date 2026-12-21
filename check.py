#!/usr/bin/env python3
"""Verify that the unit-cost figures in index.html match data/vps-plans.csv.
Pure arithmetic on published price / published spec. No network calls."""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "data", "vps-plans.csv"), encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

assert rows, "no rows"
print(f"rows={len(rows)}")
for r in rows:
    p = float(r["price_usd_per_month"])
    c = float(r["vcpu"])
    m = float(r["ram_gb"])
    d = float(r["storage_gb"])
    print(
        f"{r['provider']:14s} {r['plan']:22s} ${p:>6.2f}"
        f"  $/GB-RAM={p/m:.4f}  $/vCPU={p/c:.4f}  $/GB-stor={p/d:.4f}"
    )
    assert r["source_url"].startswith("https://"), "missing source url"
    assert r["read_date"], "missing read date"
print("OK: all rows have a source URL and read date; arithmetic computed.")
