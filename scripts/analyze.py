"""Summarize monthly Solar Cycle 25 clear-sky aurora opportunity by Arctic hub."""
import csv
from collections import defaultdict
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "solar-cycle-25-26.csv"

with CSV_PATH.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

by_hub = defaultdict(lambda: [0, 0, 0, 0])
for r in rows:
    key = (r["hub_name"], r["country_code"])
    by_hub[key][0] += int(r["night_hours_with_kp"])
    by_hub[key][1] += int(r["clear_night_hours"])
    by_hub[key][2] += int(r["g1_plus_night_hours"])
    by_hub[key][3] += int(r["clear_g1_plus_night_hours"])

tot_n = sum(v[0] for v in by_hub.values())
tot_c = sum(v[1] for v in by_hub.values())
tot_g = sum(v[2] for v in by_hub.values())
tot_gc = sum(v[3] for v in by_hub.values())

print(f"Rows: {len(rows)} | Total matched night hub-hours: {tot_n:,}")
print(f"All-night clear share (cloud <= 30%): {tot_c:,} / {tot_n:,} ({100*tot_c/tot_n:.2f}%)")
print(f"G1+ (Kp >= 5) clear share:            {tot_gc:,} / {tot_g:,} ({100*tot_gc/tot_g:.2f}%)")
print()
print("Hub | Night hrs | Clear % | G1+ hrs | Clear G1+ hrs | Clear G1+ %")
for (name, cc), (n, c, g, gc) in sorted(by_hub.items(), key=lambda kv: -kv[1][3]/max(kv[1][2], 1)):
    print(f"{name} ({cc}) | {n:,} | {100*c/n:.1f}% | {g:,} | {gc:,} | {100*gc/g:.1f}%")
