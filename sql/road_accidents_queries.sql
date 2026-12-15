-- ============================================================
-- Road Accidents in India - Data + Law Analysis: SQL Queries
-- Author: Prasad Shilate
-- Data: MoRTH "Road Accidents in India 2025" (2025 headline/safety,
--       via PTI/news reporting) + "Road Accidents in India 2023"
--       (violation table) + Rajya Sabha Unstarred Question 2989,
--       Annexure-I (state-wise 2022-2024)
-- Tables (load the CSVs in data/ with these names):
--   state_accidents  <- state_wise_accidents_2022_2024.csv
--   year_trend       <- india_year_trend_2018_2025.csv
--   causes           <- violation_causes_2023.csv
--   safety           <- safety_devices_and_road_users_2023.csv (has year column: 2023 + 2025 rows)
--   collision_2025   <- collision_types_2025.csv
--   top_states_2025  <- top_states_2025.csv (partial: top states reported for 2025)
-- Tested on SQLite. Severity = deaths per 100 accidents.
-- ============================================================

-- Q1. How big is the problem in the latest year (2025)?
SELECT year, accidents, fatalities,
       severity_deaths_per_100_accidents AS severity,
       deaths_per_day, minutes_per_death
FROM year_trend
WHERE CAST(year AS INTEGER) = 2025;

-- Q2. Which traffic violation kills the most people? (2023, with law section)
SELECT cause, accidents, fatalities,
       share_of_fatalities_pct, mv_act_section
FROM causes
WHERE cause <> 'Other causes'
ORDER BY CAST(fatalities AS INTEGER) DESC;

-- Q3. Which violation is most deadly per accident?
SELECT cause, severity_deaths_per_100_accidents AS severity, mv_act_section
FROM causes
WHERE cause <> 'Other causes'
ORDER BY CAST(severity AS REAL) DESC;

-- Q4. How many deaths are linked to no helmet / no seat belt? (2025)
SELECT group_name, fatalities, share_of_all_fatalities_pct, mv_act_section
FROM (SELECT "group" AS group_name, fatalities,
             share_of_all_fatalities_pct, mv_act_section, year
      FROM safety)
WHERE group_name IN ('No helmet', 'No seat belt')
  AND CAST(year AS INTEGER) = 2025;

-- Q5. Which states have the most deaths in 2024? (full state table; 2025 top states in top_states_2025)
SELECT state_ut, accidents, fatalities
FROM state_accidents
WHERE CAST(year AS INTEGER) = 2024
ORDER BY CAST(fatalities AS INTEGER) DESC
LIMIT 5;

-- Q6. Which states are most dangerous per accident? (severity, 1,000+ accidents)
SELECT state_ut, accidents, fatalities,
       severity_deaths_per_100_accidents AS severity
FROM state_accidents
WHERE CAST(year AS INTEGER) = 2024 AND CAST(accidents AS INTEGER) >= 1000
ORDER BY CAST(severity AS REAL) DESC
LIMIT 5;

-- Q7. Which states are safest per accident? (lowest severity, 1,000+ accidents)
SELECT state_ut, accidents, fatalities,
       severity_deaths_per_100_accidents AS severity
FROM state_accidents
WHERE CAST(year AS INTEGER) = 2024 AND CAST(accidents AS INTEGER) >= 1000
ORDER BY CAST(severity AS REAL) ASC
LIMIT 5;

-- Q8. Maharashtra deep-dive: trend 2022-2024
SELECT year, accidents, fatalities,
       severity_deaths_per_100_accidents AS severity
FROM state_accidents
WHERE state_ut = 'Maharashtra'
ORDER BY CAST(year AS INTEGER);

-- Q9. Which states got worse fastest? (death growth 2022 -> 2024, 1,000+ accidents in 2024)
SELECT a.state_ut,
       a.fatalities AS deaths_2022,
       b.fatalities AS deaths_2024,
       ROUND(100.0 * (CAST(b.fatalities AS INTEGER) - CAST(a.fatalities AS INTEGER)) / CAST(a.fatalities AS INTEGER), 1)
           AS deaths_growth_pct
FROM state_accidents a
JOIN state_accidents b
  ON a.state_ut = b.state_ut AND CAST(a.year AS INTEGER) = 2022 AND CAST(b.year AS INTEGER) = 2024
WHERE CAST(b.accidents AS INTEGER) >= 1000
ORDER BY deaths_growth_pct DESC
LIMIT 5;

-- Q10. Before/after the 2019 fine increase (note the COVID years 2020-21)
SELECT year, accidents, fatalities,
       severity_deaths_per_100_accidents AS severity
FROM year_trend
ORDER BY CAST(year AS INTEGER);

-- Q11. Collision types 2025: which crash type kills most?
SELECT collision_type, share_of_accidents_pct, share_of_fatalities_pct, fatalities
FROM collision_2025
ORDER BY CAST(share_of_fatalities_pct AS REAL) DESC;

-- Q12. Top states 2025 (partial table: only states reported in 2025 release coverage)
SELECT state_ut, accidents_2025, fatalities_2025
FROM top_states_2025
ORDER BY CAST(fatalities_2025 AS INTEGER) DESC;
