# Road Accidents in India — Data + Law Analysis

*by Prasad Shilate*

![Dashboard preview](assets/dashboard-preview.png)

**Why do 506 people die on Indian roads every day — and which laws are connected to these deaths?**

An end-to-end data analysis project using **SQL, Python (Pandas)** and an interactive dashboard, built only on **official Government of India data** (MoRTH). Every finding is connected to the Motor Vehicles Act section behind it — data plus law, not just charts.

## Business / Social Problem

In 2025, India recorded **5,03,945 road accidents and 1,84,769 deaths** — the highest toll on record, one death every **2.84 minutes** (MoRTH *Road Accidents in India 2025*, released Dec 2026). Most deaths are not "accidents" in the true sense; they are linked to known violations like over-speeding, no helmet and drunk driving. This project answers 12 questions to find **what kills people, where, and which law covers it**, so enforcement and awareness can focus where lives can actually be saved.

## Dataset (official sources only)

| File | Source | Coverage |
|---|---|---|
| `data/state_wise_accidents_2022_2024.csv` | Rajya Sabha Unstarred Question No. 2989, Annexure-I (MoRTH answer) — [sansad.in](https://sansad.in/getFile/annex/270/AU2989_CGvLtK.pdf?source=pqars) | 36 States/UTs × 2022, 2023, 2024 |
| `data/india_year_trend_2018_2025.csv` | MoRTH published year series | India totals, 2018–2025 |
| `data/collision_types_2025.csv` | MoRTH *Road Accidents in India 2025* via PTI reporting | Collision-type shares, 2025 |
| `data/top_states_2025.csv` | MoRTH 2025 report via news reporting (partial) | Top states by accidents/deaths, 2025 |
| `data/violation_causes_2023.csv` | MoRTH, *Road Accidents in India 2023* | Accidents & deaths by violation, 2023 |
| `data/safety_devices_and_road_users_2023.csv` | MoRTH 2023 report + 2025 report via PTI/news reporting | Helmet/seat-belt, road-user, road-type deaths (year column: 2023 + 2025) |

**Verification:** state rows sum exactly to the official India totals for all three years (2022: 4,61,312 / 1,68,491; 2023: 4,80,583 / 1,72,890; 2024: 4,87,707 / 1,77,175), and the causes table sums to the 2023 totals. `python/analysis.py` asserts this on every run. See `data/SOURCE_NOTES.md`.

**Honest notes:**
- **Severity** = deaths per 100 accidents, computed from the same official tables.
- A per-lakh-population state ranking is **not** shown, because official projected-population figures were not obtained. Severity is used instead of inventing a denominator.
- The 2018–2025 series is one consistent MoRTH series; older report editions revised some years, so editions are never mixed.
- **2025 figures** are from the MoRTH *Road Accidents in India 2025* report as reported by PTI and national news (Dec 12, 2026); the official PDF was not yet indexed when updated. The full 36-state 2025 table and full 2025 violation table were not in the released reporting, so state severity ranking stays **2024** and the violation chart stays **2023**, both labelled. A provisional Lok Sabha eDAR figure for 2025 (5,13,563 / 1,83,382, July 2026) differs from the final report and is **not** used.
- Two-wheeler (44.8%), pedestrian (20.4%) and age 18–45 (66.4%) shares are MoRTH-published percentages; counts are not back-calculated, to avoid fake precision.

## Tools Used

| Tool | Purpose |
|---|---|
| SQL | Answering 12 questions (`sql/road_accidents_queries.sql`, tested on SQLite) |
| Python (Pandas) | Verification + analysis (`python/analysis.py`) |
| HTML/CSS/JS | Interactive dashboard, single file, works offline (`dashboard/road-accidents-dashboard.html`) |

## Key Findings

**2025: 5,03,945 accidents (+3.3%), 1,84,769 deaths (+4.3%) — 506 deaths/day, 58 accidents/hour, 1 death every 2.84 minutes, severity 36.7.**

| Finding | Numbers |
|---|---|
| Over-speeding is the biggest killer | 70.4% of deaths in 2025 (1,30,134 deaths); 68.4% of accidents, 68.1% of deaths in 2023 — Section 183 |
| Deadliest collision type (2025) | Hit from back: 25.9% of accidents, 23.9% of deaths (44,114); head-on 18.9% (34,852); hit-and-run 10.7% of accidents but 15.5% of deaths |
| Most deadly violation per accident | Mobile phone while driving: 40.5 deaths/100 accidents; drunken driving: 40.2 — Sections 184, 185 |
| No helmet | 59,161 deaths in 2025 (54,568 in 2023) — Section 129/194D, fine ₹1,000 + 3-month disqualification |
| No seat belt | 14,712 deaths in 2025 (16,025 in 2023) — Section 194B, fine ₹1,000 |
| Who dies | Two-wheeler riders 88,070 deaths (47.7%, 2025), pedestrians 37,681 (20.4%, 2025), age 18–45 = 66.4% of deaths (2023) |
| Where deaths happen (2025) | National Highways 67,644 (36.6%) on ~2.1% of road network, State Highways 40,269 (21.8%), other roads 76,856 (41.6%) |
| Most deaths (2025) | Uttar Pradesh 27,205 (+12.8%); Tamil Nadu 18,503; Maharashtra 16,030; Madhya Pradesh 15,976; Karnataka 12,343 |
| Most accidents (2025) | Tamil Nadu 71,221; Madhya Pradesh 58,183; Uttar Pradesh 50,769; Kerala 49,888; Karnataka 43,141 |
| Most dangerous per accident (2024) | Bihar severity 80.5, Jharkhand 79.2, Punjab 78.5 (India: 36.3) |
| Safest per accident (2024) | Kerala severity 7.9, Goa 10.7 — many reported accidents, far fewer deaths each |
| Maharashtra | 2025: 36,766 accidents, 16,030 deaths (3rd, 8.7% of India), severity 43.6 vs India 36.7. 2023: 35,243 accidents (6th), 15,366 deaths (3rd) |
| Fines vs deaths | Fines rose in Sept 2019; deaths still rose 22.3% from 2019 (1,51,113) to 2025 (1,84,769). The 2020–21 fall was COVID lockdown, not fines alone |

## Data + Law Table

| Violation | MV Act section | Central penalty | Deaths 2023 |
|---|---|---|---|
| Over-speeding | 183 | ₹1,000–₹2,000 (light vehicle) | 1,17,682 |
| Wrong-side / lane indiscipline | 184 | ₹1,000–₹5,000 and/or 6 months–1 year jail | 9,432 |
| Drunken driving | 185 | Up to ₹10,000 and/or up to 6 months jail (first offence) | 3,674 |
| Mobile phone while driving | 184 | ₹1,000–₹5,000 and/or 6 months–1 year jail | 2,884 |
| Jumping red light | 184 | ₹1,000–₹5,000 and/or 6 months–1 year jail | 818 |
| No helmet | 129 / 194D | ₹1,000 + 3-month licence disqualification | 54,568 |
| No seat belt | 194B | ₹1,000 | 16,025 |
| Driving without licence | 3 / 181 | ₹5,000 and/or up to 3 months jail | — |

Central Act penalties; states may notify different compounding amounts.

## What-If: Lives We Can Save (estimate)

- Halving no-helmet deaths → **~29,580 lives/year** saved (16.0% of all road deaths).
- Cutting over-speeding deaths by 10% → **~13,013 lives/year** saved.

Simple arithmetic from 2025 MoRTH counts — an indication of scale, not a promise.

## 2027 Forecast (indicative)

On the 2023–2025 linear trend: **~5,25,788 accidents and ~1,96,096 deaths in 2027** if nothing changes. A trend line, not a prediction model.

## Dashboard Features

- **Risk clock + live counters (estimate):** estimated deaths so far today and this year at the 2025 rate (506/day), with a 171-second countdown ring — one death every 2.84 minutes. Clearly labelled estimate, not a real-time count.
- **Year slider 2018–2025:** drag to see accidents, deaths and severity for any year, with COVID (2020–21) and 2019 fine-increase annotations.
- **State vs India comparison:** the state selector shows each state's severity against the India average for that year (▲ above / ▼ below).
- **Collision types 2025:** rear-end, head-on, hit-from-side and hit-and-run shares.
- State selector (2022–2024), severity ranking on one common scale, Maharashtra deep-dive, what-if and forecast cards.

## Recommendations

1. **Speed enforcement first** — it is connected to 2 of every 3 deaths; focus on highways and known black spots.
2. **Helmet enforcement with the 3-month disqualification actually applied** — the single biggest quick win in the data.
3. **Treat phone use and drunk driving as high-severity offences** — fewer cases, but the deadliest per accident.
4. **Learn from low-severity states** (Kerala 7.9, Goa 10.7): better reporting, trauma care and road design deserve study before copying only fines.
5. **Maharashtra needs a severity plan**, not just accident counts — 43.6 deaths/100 accidents vs 36.7 for India (2025).

## Project Structure

```
road-accidents-india-project/
├── README.md
├── results.json
├── data/
│   ├── state_wise_accidents_2022_2024.csv
│   ├── india_year_trend_2018_2025.csv
│   ├── collision_types_2025.csv
│   ├── top_states_2025.csv
│   ├── violation_causes_2023.csv
│   ├── safety_devices_and_road_users_2023.csv
│   └── SOURCE_NOTES.md
├── sql/
│   └── road_accidents_queries.sql      (12 questions, SQLite-tested)
├── python/
│   ├── analysis.py                     (verifies totals, prints findings)
│   └── build_dashboard.py              (builds the HTML dashboard)
├── dashboard/
│   └── road-accidents-dashboard.html   (open in any browser, offline)
├── assets/
│   └── dashboard-preview.png
└── docs/
    └── marathi-summary.md
```

## How to Run

```bash
cd road-accidents-india-analysis
python python/analysis.py          # verifies totals, prints findings, writes results.json
python python/build_dashboard.py   # builds dashboard/road-accidents-dashboard.html
```

Open `dashboard/road-accidents-dashboard.html` in a browser — it has a state selector and a live "deaths so far today" estimate counter. Run the SQL after loading the CSVs as tables named `state_accidents`, `year_trend`, `causes`, `safety`, `collision_2025`, `top_states_2025` (see file header).

## Limitations

- Aggregate official tables only — no accident-level records, so no ML prediction is claimed.
- Reporting quality differs by state; severity comparisons partly reflect reporting (e.g. Kerala reports many minor accidents).
- What-if and forecast numbers are labelled estimates/indicative, not causal claims.
- Fine amounts are central Act figures; actual challan amounts vary by state.

## Author

**Prasad Shilate** — BE, Artificial Intelligence & Data Science (2027), Anantrao Pawar College of Engineering & Research, Pune.
LinkedIn: [prasad-shilate-b7b830377](https://www.linkedin.com/in/prasad-shilate-b7b830377) · GitHub: [prasadshilate](https://github.com/prasadshilate)
