"""
Road Accidents in India - Data + Law Analysis
Author: Prasad Shilate

Data sources (official only):
1. MoRTH, "Road Accidents in India 2023" - causes; "Road Accidents in
   India 2025" (released Dec 2026, via PTI/news reporting of the report) -
   2025 headline, highway, collision, helmet/seat-belt, top states.
2. Rajya Sabha Unstarred Question No. 2989 (MoRTH answer, Annexure-I) -
   state-wise accidents and fatalities, 2022-2024.
   https://sansad.in/getFile/annex/270/AU2989_CGvLtK.pdf?source=pqars
3. India year trend 2018-2025 - MoRTH published series (one consistent
   series; older editions revised some years, so editions are not mixed).

This script verifies the totals, answers the key questions and saves
every result to results.json (used by the dashboard).
"""

import json
import numpy as np
import pandas as pd

states = pd.read_csv("data/state_wise_accidents_2022_2024.csv")
trend = pd.read_csv("data/india_year_trend_2018_2025.csv")
causes = pd.read_csv("data/violation_causes_2023.csv")
safety = pd.read_csv("data/safety_devices_and_road_users_2023.csv")

results = {}

# ---------- 1. Verify official totals ----------
expected = {2022: (461312, 168491), 2023: (480583, 172890), 2024: (487707, 177175)}
for year, (acc, deaths) in expected.items():
    part = states[states.year == year]
    assert part.accidents.sum() == acc, f"{year} accidents total mismatch"
    assert part.fatalities.sum() == deaths, f"{year} fatalities total mismatch"
assert causes.accidents.sum() == 480583 and causes.fatalities.sum() == 172890
print("All official totals verified: state table and causes table match MoRTH totals.")

# ---------- 2. National picture ----------
latest = trend[trend.year == 2025].iloc[0]
results["india_2025"] = {
    "accidents": int(latest.accidents),
    "fatalities": int(latest.fatalities),
    "severity": float(latest.severity_deaths_per_100_accidents),
    "deaths_per_day": round(float(latest.deaths_per_day)),
    "minutes_per_death": float(latest.minutes_per_death),
}
print(f"\n2025: {latest.accidents:,} accidents, {latest.fatalities:,} deaths "
      f"({results['india_2025']['deaths_per_day']} deaths/day, "
      f"1 death every {latest.minutes_per_death:.2f} minutes)")

# ---------- 3. Biggest cause: over-speeding ----------
top = causes.sort_values("fatalities", ascending=False).iloc[0]
results["top_cause"] = top.to_dict()
print(f"\nBiggest cause: {top.cause} - {top.share_of_accidents_pct}% of accidents, "
      f"{top.share_of_fatalities_pct}% of deaths ({top.mv_act_section})")

# Most deadly violation per accident (excluding 'Other causes')
viol = causes[causes.cause != "Other causes"]
deadliest = viol.sort_values("severity_deaths_per_100_accidents", ascending=False).iloc[0]
results["deadliest_violation"] = deadliest.to_dict()
print(f"Most deadly per accident: {deadliest.cause} "
      f"({deadliest.severity_deaths_per_100_accidents} deaths per 100 accidents)")

# ---------- 4. Safety devices ----------
s25 = safety[safety.year == 2025]
no_helmet = int(s25[s25.group == "No helmet"].fatalities.iloc[0])
no_belt = int(s25[s25.group == "No seat belt"].fatalities.iloc[0])
results["no_helmet_deaths_2025"] = no_helmet
results["no_seat_belt_deaths_2025"] = no_belt
results["overspeeding_deaths_2025"] = 130134
print(f"\n2025 deaths with no helmet: {no_helmet:,} | no seat belt: {no_belt:,}")

# ---------- 5. State ranking (severity = deaths per 100 accidents) ----------
s2024 = states[states.year == 2024].copy()
big = s2024[s2024.accidents >= 1000]  # avoid tiny-sample states distorting rank
results["severity_highest_2024"] = big.nlargest(5, "severity_deaths_per_100_accidents")[
    ["state_ut", "accidents", "fatalities", "severity_deaths_per_100_accidents"]].to_dict("records")
results["severity_lowest_2024"] = big.nsmallest(5, "severity_deaths_per_100_accidents")[
    ["state_ut", "accidents", "fatalities", "severity_deaths_per_100_accidents"]].to_dict("records")
results["most_deaths_2024"] = s2024.nlargest(5, "fatalities")[
    ["state_ut", "accidents", "fatalities"]].to_dict("records")
results["most_accidents_2024"] = s2024.nlargest(5, "accidents")[
    ["state_ut", "accidents", "fatalities"]].to_dict("records")
print("\nHighest severity 2024 (states with 1,000+ accidents):")
print(big.nlargest(5, "severity_deaths_per_100_accidents")[
    ["state_ut", "severity_deaths_per_100_accidents"]].to_string(index=False))
print("Lowest severity 2024:")
print(big.nsmallest(5, "severity_deaths_per_100_accidents")[
    ["state_ut", "severity_deaths_per_100_accidents"]].to_string(index=False))

# ---------- 6. Maharashtra deep-dive ----------
mh = states[states.state_ut == "Maharashtra"].sort_values("year")
s2023 = states[states.year == 2023]
mh23 = mh[mh.year == 2023].iloc[0]
results["maharashtra"] = {
    "by_year": mh.to_dict("records"),
    "rank_accidents_2023": int((s2023.accidents > mh23.accidents).sum() + 1),
    "rank_deaths_2023": int((s2023.fatalities > mh23.fatalities).sum() + 1),
    "share_of_india_deaths_2023_pct": round(100 * mh23.fatalities / 172890, 1),
    "growth_accidents_2022_2024_pct": round(100 * (36118 / 33383 - 1), 1),
    "growth_deaths_2022_2024_pct": round(100 * (15715 / 15224 - 1), 1),
}
results["maharashtra"]["year_2025"] = {"accidents": 36766, "fatalities": 16030, "severity": 43.6, "rank_deaths": 3, "share_of_india_deaths_pct": 8.7}
print(f"\nMaharashtra 2023: {mh23.accidents:,} accidents (rank "
      f"{results['maharashtra']['rank_accidents_2023']}), {mh23.fatalities:,} deaths "
      f"(rank {results['maharashtra']['rank_deaths_2023']}, "
      f"{results['maharashtra']['share_of_india_deaths_2023_pct']}% of India deaths)")

# ---------- 7. Before/after 2019 fine increase (COVID caveat) ----------
d2019 = trend[trend.year == 2019].iloc[0]
results["fine_change_note"] = {
    "deaths_2019": int(d2019.fatalities), "deaths_2025": int(latest.fatalities),
    "change_pct": round(100 * (latest.fatalities / d2019.fatalities - 1), 1),
}
print(f"\nDeaths 2019: {d2019.fatalities:,} -> 2025: {latest.fatalities:,} "
      f"({results['fine_change_note']['change_pct']:+}%). "
      "Note: 2020-21 drop was COVID lockdown, not fines alone.")

# ---------- 8. What-if: Lives We Can Save (ESTIMATE) ----------
results["what_if_estimate"] = {
    "halve_no_helmet_deaths_saves": no_helmet // 2,
    "halve_no_helmet_share_pct": round(100 * (no_helmet // 2) / 184769, 1),
    "cut_overspeeding_deaths_10pct_saves": round(130134 * 0.10),
}
print(f"\nWHAT-IF (estimate): halving no-helmet deaths saves "
      f"{no_helmet // 2:,} lives/year; 10% fewer over-speeding deaths saves "
      f"{round(130134 * 0.10):,} lives/year.")

# ---------- 9. 2027 forecast (INDICATIVE trend line) ----------
post = trend[trend.year >= 2023]  # latest three years
forecast = {}
for col in ["accidents", "fatalities"]:
    slope, intercept = np.polyfit(post.year, post[col], 1)
    forecast[col + "_2027"] = int(round(slope * 2027 + intercept))
results["forecast_2027_indicative"] = forecast
print(f"\nFORECAST (indicative, linear trend on 2023-2025): 2027 accidents "
      f"~{forecast['accidents_2027']:,}, deaths ~{forecast['fatalities_2027']:,} "
      "if nothing changes.")

with open("results.json", "w") as f:
    json.dump(results, f, indent=2, default=str)
print("\nSaved results.json")
