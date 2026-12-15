# Data Source Notes

All numbers in this project come from official Government of India sources.
No number is estimated except where clearly labelled (what-if, forecast,
deaths-so-far-today counter).

## 1. state_wise_accidents_2022_2024.csv
- **Source:** Rajya Sabha Unstarred Question No. 2989, Annexure-I — Ministry of
  Road Transport and Highways (MoRTH) answer, state-wise road accidents and
  fatalities for calendar years 2022, 2023 and 2024.
- **URL:** https://sansad.in/getFile/annex/270/AU2989_CGvLtK.pdf?source=pqars
- **Verification:** the 36 State/UT rows sum exactly to the printed All-India
  totals — 2022: 4,61,312 accidents / 1,68,491 fatalities;
  2023: 4,80,583 / 1,72,890; 2024: 4,87,707 / 1,77,175.
  `python/analysis.py` asserts these sums on every run.
- `severity_deaths_per_100_accidents` is computed: 100 × fatalities / accidents.
- Dadra & Nagar Haveli 2022 values carry a "*" footnote in the annexure;
  values are used as printed (196 accidents, 90 fatalities).
- Lakshadweep 2024: 0 accidents, 0 fatalities as printed; severity left blank.

## 2. india_year_trend_2018_2025.csv
- **Source:** MoRTH published India totals, one consistent series:
  2018: 4,67,044 / 1,51,417 · 2019: 4,49,002 / 1,51,113 ·
  2020: 3,66,138 / 1,31,714 · 2021: 4,12,432 / 1,53,972 ·
  2022: 4,61,312 / 1,68,491 · 2023: 4,80,583 / 1,72,890 ·
  2024: 4,87,707 / 1,77,175 · 2025: 5,03,945 / 1,84,769.
- Older MoRTH report editions revised some years (for example 2020 appears
  differently in older editions). This project uses one series only and does
  not mix editions.
- `deaths_per_day` and `minutes_per_death` are computed from fatalities.
- 2020–2021 were COVID lockdown years; the fall in those years must not be
  credited to the September 2019 fine increase.

## 3. violation_causes_2023.csv
- **Source:** MoRTH, *Road Accidents in India 2023* — accidents and fatalities
  by traffic violation: over-speeding 3,28,727 / 1,17,682; wrong-side/lane
  indiscipline 25,242 / 9,432; drunken driving 9,143 / 3,674; mobile phone
  7,122 / 2,884; jumping red light 2,440 / 818; other causes 1,07,909 / 38,400.
- **Verification:** rows sum exactly to the 2023 India totals
  (4,80,583 accidents, 1,72,890 fatalities).
- Shares and severity are computed. `mv_act_section` is the Motor Vehicles
  Act, 1988 section for that violation.

## 4. safety_devices_and_road_users_2023.csv
- **Source:** MoRTH, *Road Accidents in India 2023*.
- Exact counts: no-helmet deaths 54,568; no-seat-belt deaths 16,025;
  National Highways 63,112; State Highways 39,439; other roads 70,339
  (road-type rows sum to 1,72,890).
- Published percentages only: two-wheeler riders 44.8% of deaths,
  pedestrians 20.4%, age 18–45 = 66.4%. Fatalities are left blank for these
  rows instead of back-calculating counts from rounded percentages.

## Law sections and penalties
Motor Vehicles Act, 1988 (as amended in 2019), central penalties:
Section 183 over-speeding ₹1,000–₹2,000 (light vehicle);
Section 184 dangerous driving (wrong-side, red-light, mobile phone)
₹1,000–₹5,000 and/or 6 months–1 year imprisonment;
Section 185 drunken driving up to ₹10,000 and/or up to 6 months (first offence);
Section 129/194D no helmet ₹1,000 + 3-month licence disqualification;
Section 194B no seat belt ₹1,000;
Section 3/181 driving without licence ₹5,000 and/or up to 3 months.
States may notify different compounding amounts, so actual challan amounts vary.

## What is NOT in this project, and why
- **Per-lakh-population state ranking:** official projected-population figures
  for each state/year were not obtained, so no denominator was invented.
  Severity (deaths per 100 accidents) is used for ranking instead.
- **City-level (Pune/Nashik) numbers:** not verified from an official table
  in this build, so Maharashtra is analysed at state level only.
- **Time-of-day analysis:** exact MoRTH table not verified in this build,
  so the feature was dropped rather than filled with unverified numbers.

## 5. 2025 update (MoRTH "Road Accidents in India 2025")
- Report released Dec 11-12, 2026. Official PDF was not yet indexed on
  morth.nic.in when this update was made (Dec 14, 2026), so 2025 figures
  are taken from PTI and national-news reporting of the report:
  ThePrint/PTI (Dec 12, 2026), Times of India, Economic Times,
  Deccan Herald, DT Next, Free Press Journal.
- Verified 2025: 5,03,945 accidents (+3.3%), 1,84,769 deaths (+4.3%),
  4,94,321 injured (+4.9%), 1,71,136 fatal accidents, 506 deaths/day,
  58 accidents/hour, severity 36.7.
- Highways 2025: NH 1.55 lakh accidents (30.7%), 67,644 deaths (36.6%);
  SH 1.04 lakh (20.8%), 40,269 deaths (21.8%); other roads 2.45 lakh
  (48.5%), 76,856 deaths (41.6%). Deaths sum to 1,84,769.
- Collision 2025: hit from back 25.9% accidents / 23.9% deaths (44,114);
  head-on 19.2% / 18.9% (34,852); hit from side 17.5% accidents;
  hit-and-run 10.7% accidents / 15.5% deaths.
- Safety 2025: no helmet 59,161 deaths; no seat belt 14,712;
  two-wheeler riders 88,070; pedestrians 37,681.
- Violations 2025 (partial): over-speeding 1,30,134 deaths (70.4%);
  wrong-side driving 8,751 deaths. Full 2025 violation table not in
  released reporting, so violation_causes_2023.csv stays 2023.
- Top states 2025 (partial, top_states_2025.csv): deaths UP 27,205,
  Tamil Nadu 18,503, Maharashtra 16,030, Madhya Pradesh 15,976,
  Karnataka 12,343; accidents Tamil Nadu 71,221, MP 58,183,
  UP 50,769, Kerala 49,888, Karnataka 43,141, Maharashtra 36,766.
  Full 36-state 2025 table not obtained, so state severity ranking
  stays 2024 (labelled).
- NOT used: provisional Lok Sabha eDAR 2025 figure (5,13,563 accidents /
  1,83,382 deaths, July 2026) — superseded by the final report.
