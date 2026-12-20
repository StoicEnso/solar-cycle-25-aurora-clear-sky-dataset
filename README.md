# Solar Cycle 25 Clear-Sky Aurora Dataset (2024 to 2026)

![Solar Cycle 25 Clear-Sky Aurora Odds Across 8 Arctic Hubs](charts/auroraoval-solar-cycle-25-clear-sky-odds-1200x675.png)

Monthly public-source reanalysis dataset matching NOAA SWPC archived 3-hour estimated planetary K (Kp) values to hourly ERA5 total cloud cover across eight Arctic aurora-viewing hubs from January 2024 through November 2026 (`271` monthly hub rows, `92,502` matched nighttime hub-hours).

Canonical study and interactive charts: [Solar Cycle 25, 2024 to 26: Geomagnetic Activity and Clear-Sky Opportunity](https://auroraoval.com/studies/solar-cycle-25-26-clear-sky-aurora-odds)

Live CSV source endpoint: `https://auroraoval.com/api/studies/solar-cycle-25-26.csv`

## Related Live Guides & Remote MCP

- Clear-sky guide: [Aurora Forecast vs. Cloud Cover](https://auroraoval.com/guides/aurora-forecast-vs-cloud-cover)
- 3-way hub comparison: [Tromso vs. Abisko vs. Rovaniemi Clear-Sky Aurora Comparison](https://auroraoval.com/compare/tromso-vs-abisko-vs-rovaniemi-aurora)
- Lodge & hospitality displays: [Lodge Lobby TV Dashboard](https://auroraoval.com/lodge-lobby-tv-dashboard)
- Clear-sky odds research hub: [Clear-Sky Aurora Odds Research Hub](https://auroraoval.com/research/clear-sky-aurora-odds)
- Live MCP & API documentation: [auroraoval.com/docs](https://auroraoval.com/docs)
- Remote MCP endpoint (Streamable HTTP, read-only): `https://auroraoval.com/mcp`
- Google A2A Agent Card (live JSON): `https://auroraoval.com/.well-known/agent.json`
- Companion MIT MCP connector repo: [StoicEnso/auroraoval-mcp](https://github.com/StoicEnso/auroraoval-mcp)

## Live `/tonight/*` Arctic & Nordic Destination Hubs (14 Locations)

While the 35-month historical ERA5 reanalysis CSV covers the `8` core study hubs (`Yellowknife`, `Fairbanks`, `Reykjavik`, `Whitehorse`, `Saariselka`, `Rovaniemi`, `Abisko`, `Tromso`), live clear-sky tonight forecasts now cover `14` Arctic and Nordic destinations:

- **Norway:** [Tromso](https://auroraoval.com/tonight/tromso), [Alta](https://auroraoval.com/tonight/alta), [Lofoten](https://auroraoval.com/tonight/lofoten)
- **Finland:** [Rovaniemi](https://auroraoval.com/tonight/rovaniemi), [Saariselka](https://auroraoval.com/tonight/saariselka), [Ivalo](https://auroraoval.com/tonight/ivalo), [Levi](https://auroraoval.com/tonight/levi)
- **Sweden:** [Abisko](https://auroraoval.com/tonight/abisko), [Kiruna](https://auroraoval.com/tonight/kiruna)
- **Iceland:** [Reykjavik](https://auroraoval.com/tonight/reykjavik), [Akureyri](https://auroraoval.com/tonight/akureyri)
- **Canada:** [Yellowknife](https://auroraoval.com/tonight/yellowknife), [Whitehorse](https://auroraoval.com/tonight/whitehorse)
- **United States:** [Fairbanks](https://auroraoval.com/tonight/fairbanks)

## Official Mirrors

- Kaggle (CC BY 4.0): [Solar Cycle 25 Aurora Clear-Sky Dataset](https://www.kaggle.com/datasets/ihusan00/solar-cycle-25-aurora-clear-sky-dataset)

## Video Walkthroughs

Channel: [AuroraOval on YouTube (`@AuroraOvalApp`)](https://www.youtube.com/channel/UC9xEkyr4OKcdWkwq9DEqIUg)

- [Best Northern Lights Forecast App 2027 (Why Kp Lies in Clouds)](https://youtu.be/dIc78oHbFak) (live walkthrough combining L1 solar wind, `< -12°` astronomical darkness, and hourly cloud cover)
- [Why 80% of Aurora Storms Are Clouded Out (Best Aurora Tools 2027)](https://youtu.be/zUsVA8tfNTo) (Solar Cycle 25 reanalysis chart, clear-sky odds, embeddable widgets, and Remote MCP overview)
- [Why Kp 5 Aurora Alerts Wake You Up Under Clouds #shorts](https://youtube.com/shorts/loXyT3CLlbo) (60-second Short explaining why planetary Kp alerts need local cloud filtering)

## Key Findings

- Across `92,502` matched nighttime hub-hours (`is_day = 0`), `17,070` hours (`18.5%`) had modelled ERA5 total cloud cover at or below `30%`.
- During geomagnetic storm hours (`Kp >= 5`, G1 threshold), `3,739` hub-hours occurred across the eight hubs, and `748` (`20.0%`) had clear modelled skies. Roughly `80.0%` of storm hub-hours were clouded out.
- Per-hub G1+ clear-sky range across the 35-month study (`Jan 2024` to `Nov 2026`): Yellowknife `30.7%` (`127/414` G1+ hours clear) versus Tromso `9.4%` (`46/490` G1+ hours clear).

## File Inventory

| File | Description |
| :- | :- |
| `charts/auroraoval-solar-cycle-25-clear-sky-odds-1200x675.png` | Solar Cycle 25 clear-sky aurora odds chart across 8 Arctic hubs (1200x675 PNG) |
| `data/solar-cycle-25-26.csv` | 271 monthly rows across 8 Arctic hubs (Jan 2024 to Nov 2026) |
| `scripts/analyze.py` | Zero-dependency Python script that prints overall and per-hub clear-sky shares |
| `LICENSE` | Creative Commons Attribution 4.0 International (CC BY 4.0) |

## Schema (`data/solar-cycle-25-26.csv`)

| Column | Type | Description |
| :- | :- | :- |
| `month_utc` | string (`YYYY-MM`) | Calendar month in UTC |
| `hub_slug` | string | Stable hub identifier |
| `hub_name` | string | Destination name |
| `country_code` | string (ISO-2) | Country code (`CA`, `FI`, `IS`, `NO`, `SE`, `US`) |
| `night_hours_with_kp` | integer | Nighttime hours (`is_day = 0`) with a matching NOAA Kp block and non-missing cloud cover |
| `clear_night_hours` | integer | Nighttime hours with ERA5 total cloud cover `<= 30%` |
| `clear_night_pct` | float | `clear_night_hours / night_hours_with_kp * 100` |
| `g1_plus_night_hours` | integer | Nighttime hours where estimated planetary `Kp >= 5` |
| `clear_g1_plus_night_hours` | integer | G1+ nighttime hours with ERA5 total cloud cover `<= 30%` |
| `clear_g1_plus_pct` | float (nullable) | Clear share during G1+ hours; blank when `g1_plus_night_hours` is `0` |
| `noaa_monthly_sunspot_number` | float | NOAA SWPC observed monthly sunspot number (solar-cycle context only) |

## Methodology & Limitations

- Geomagnetic index: NOAA NCEI / SWPC Daily Geomagnetic Data quarterly archives (2024 Q1 to 2026 Q4), reading eight 3-hour estimated planetary K values per UTC day (`0` to `9`).
- Cloud cover and darkness: Open-Meteo Historical Weather API (ERA5 hourly total cloud cover and `is_day` flag in UTC for 1 January 2024 through 30 November 2026).
- Solar-cycle context: NOAA SWPC observed monthly sunspot indices (not used in clear-sky share calculations).
- Counts are reported in hub-hours; a single NOAA Kp block appears across multiple hubs and should not be treated as independent storms.
- ERA5 is a reanalysis model rather than an on-site sky camera. `is_day = 0` marks sun below the horizon and excludes June polar-daylight months where no nighttime rows occur. Moonlight, terrain obstruction, and auroral oval intensity are outside this dataset.
- Historical comparison only; not a forecast or probability of seeing aurora on a specific night.

## Quick Start (Python)

```python
import csv

with open("data/solar-cycle-25-26.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

night_hrs = sum(int(r["night_hours_with_kp"]) for r in rows)
g1_hrs = sum(int(r["g1_plus_night_hours"]) for r in rows)
g1_clear = sum(int(r["clear_g1_plus_night_hours"]) for r in rows)
print(f"{len(rows)} rows | {night_hrs:,} night hrs | {g1_clear}/{g1_hrs} clear G1+ hrs ({100*g1_clear/g1_hrs:.2f}%)")
```

Run the included summary script:

```bash
python3 scripts/analyze.py
```

## Citation & License

Licensed under [CC BY 4.0](LICENSE). Upstream NOAA SWPC/NCEI data are U.S. public domain; Open-Meteo/ERA5 historical weather data retain their original attribution terms.

Cite as:

> AuroraOval (2026). *Solar Cycle 25, 2024 to 26: geomagnetic activity and clear-sky aurora opportunity*. Public-source reanalysis dataset, Luli Labs Limited. https://auroraoval.com/studies/solar-cycle-25-26-clear-sky-aurora-odds

Maintained by Luli Labs Limited (UK Company No. 16050221), independent observatory tool, not affiliated with NOAA or any government agency.
