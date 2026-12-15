"""
Builds dashboard/road-accidents-dashboard.html from the CSV data.
Single self-contained file: no external libraries, works offline.
Author: Prasad Shilate
"""
import json
import pandas as pd

states = pd.read_csv("data/state_wise_accidents_2022_2024.csv")
trend = pd.read_csv("data/india_year_trend_2018_2025.csv")
causes = pd.read_csv("data/violation_causes_2023.csv")

state_json = json.dumps({
    name: [[None if pd.isna(v) else v for v in row]
           for row in g.sort_values("year")[["year", "accidents", "fatalities",
          "severity_deaths_per_100_accidents"]].values.tolist()]
    for name, g in states.groupby("state_ut")
})


trend_json = json.dumps({str(int(r.year)): [int(r.accidents), int(r.fatalities),
                        float(r.severity_deaths_per_100_accidents)]
                        for r in trend.itertuples()})

def bars(rows, color="#E53935", scale_max=None):
    """rows: list of (label, value, display) -> horizontal bar HTML.

    scale_max lets two side-by-side charts share one scale, so bar
    lengths stay honestly comparable between them.
    """
    mx = scale_max if scale_max is not None else max(v for _, v, _ in rows)
    out = []
    for label, v, disp in rows:
        pct = 100 * v / mx
        out.append(f'<div class="row"><span class="lab">{label}</span>'
                   f'<div class="track"><div class="bar" style="width:{pct:.1f}%;background:{color}"></div></div>'
                   f'<span class="val">{disp}</span></div>')
    return "\n".join(out)


trend_rows = [(str(int(r.year)), r.fatalities, f"{int(r.fatalities):,}")
              for r in trend.itertuples()]
cause_rows = [(f"{r.cause} ({r.mv_act_section})" if r.mv_act_section != "-" else r.cause,
               r.fatalities, f"{int(r.fatalities):,} ({r.share_of_fatalities_pct}%)")
              for r in causes.sort_values("fatalities", ascending=False).itertuples()]
s24 = states[states.year == 2024]
big = s24[s24.accidents >= 1000]
sev_hi = [(r.state_ut, r.severity_deaths_per_100_accidents,
           f"{r.severity_deaths_per_100_accidents}")
          for r in big.nlargest(6, "severity_deaths_per_100_accidents").itertuples()]
sev_lo = [(r.state_ut, r.severity_deaths_per_100_accidents,
           f"{r.severity_deaths_per_100_accidents}")
          for r in big.nsmallest(6, "severity_deaths_per_100_accidents")
          .sort_values("severity_deaths_per_100_accidents", ascending=False).itertuples()]
deaths_rows = [(r.state_ut, r.fatalities, f"{int(r.fatalities):,}")
               for r in s24.nlargest(6, "fatalities").itertuples()]
mh = states[states.state_ut == "Maharashtra"].sort_values("year")
mh_rows = [(str(int(r.year)), r.fatalities,
            f"{int(r.accidents):,} accidents, {int(r.fatalities):,} deaths")
           for r in mh.itertuples()]

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Road Accidents in India — Data + Law Analysis | by Prasad Shilate</title>
<style>
*{{box-sizing:border-box}}
body{{font-family:Arial,Helvetica,sans-serif;margin:0;background:#0B1622;color:#E8F0F7;line-height:1.5}}
header{{background:linear-gradient(180deg,#102944,#0B1622);color:#fff;border-bottom:1px solid #22384E}}
.wrap{{max-width:1100px;margin:0 auto;padding:0 24px}}
header .wrap{{padding-top:32px;padding-bottom:28px}}
header h1{{margin:0 0 8px;font-size:30px;line-height:1.25;color:#fff}}
header p{{margin:0;color:#A9BAC9;max-width:820px}}
.byline{{color:#E53935;font-weight:bold;margin-bottom:6px}}
.pills{{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}}
.pill{{border:1px solid #35526E;background:#13293D;color:#fff;font-weight:bold;font-size:13px;padding:8px 16px;border-radius:999px}}
main.wrap{{padding-top:24px;padding-bottom:8px}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:16px}}
.card{{background:#15222F;border:1px solid #263D55;border-radius:16px;padding:20px 18px;display:flex;flex-direction:column;justify-content:flex-start;min-height:118px}}
.card .big{{font-size:34px;font-weight:bold;color:#E53935;line-height:1.15;font-variant-numeric:tabular-nums}}
.card .lab3{{color:#fff;font-weight:bold;font-size:15px;margin-top:8px;line-height:1.4}}
.card .sub{{color:#93A9BC;font-size:13px;margin-top:6px;line-height:1.45}}
section{{background:#0F1E2E;border:1px solid #22384E;border-radius:16px;padding:22px 24px;margin-bottom:16px}}
h2{{margin:0 0 14px;font-size:20px;line-height:1.35;padding-bottom:10px;border-bottom:1px solid #22384E;color:#fff}}
h3{{margin:18px 0 10px;font-size:15px;color:#9FC3E5}}
h3:first-of-type{{margin-top:4px}}
p{{margin:0 0 12px;color:#D7E4EF}}
b{{color:#fff}}
.note{{color:#93A9BC;font-size:13px;line-height:1.55;margin:12px 0 0}}
.grid-2{{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:stretch}}
.grid-2>section,.grid-2>div{{margin-bottom:16px}}
.grid-2>div>h3{{margin-top:0}}
.row{{display:grid;grid-template-columns:270px 1fr minmax(120px,195px);grid-template-areas:"lab track val";align-items:center;column-gap:12px;margin:7px 0}}
.lab{{grid-area:lab;font-size:13px;text-align:right;line-height:1.35;color:#C7D5E2}}
.track{{grid-area:track;background:#22384E;border-radius:4px;height:20px;overflow:hidden}}
.bar{{height:100%;border-radius:4px;min-width:2px}}
.val{{grid-area:val;font-size:13px;font-weight:bold;color:#DCE8F2;font-variant-numeric:tabular-nums;line-height:1.35}}
.grid-2 .row{{grid-template-columns:115px 1fr 62px}}
.table-wrap{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
td,th{{border-bottom:1px solid #22384E;padding:9px 10px;text-align:left;vertical-align:top;color:#D7E4EF}}
th{{background:#1C3A57;color:#fff;font-size:13px}}
tr:last-child td{{border-bottom:none}}
table.law td:nth-child(4),table.law th:nth-child(4){{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
#stateOut td:nth-child(n+2),#stateOut th:nth-child(n+2){{text-align:right;font-variant-numeric:tabular-nums}}
select{{padding:9px 12px;font-size:15px;border:2px solid #35526E;color:#fff;font-weight:bold;border-radius:8px;width:min(340px,100%);background:#15222F}}
.clock-grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:stretch}}
.clock-box{{background:#1C2F42;border:1px solid #2A435E;border-radius:16px;padding:18px;text-align:center;display:flex;flex-direction:column;justify-content:center}}
.clock-box .lab2{{font-size:13px;color:#A9BAC9;font-weight:bold;text-transform:uppercase;letter-spacing:.06em}}
#counter,#yearCounter{{font-size:46px;font-weight:bold;color:#E53935;line-height:1.1;margin:6px 0;font-variant-numeric:tabular-nums}}
.ring-wrap{{display:flex;align-items:center;justify-content:center;gap:18px;flex-wrap:wrap}}
.ring{{width:150px;height:150px;flex:0 0 auto}}
.ring circle{{fill:none;stroke-width:12}}
.ring .bg{{stroke:#2A435E}}
.ring .fg{{stroke:#E53935;stroke-linecap:round;transform:rotate(-90deg);transform-origin:50% 50%}}
.ring-num{{font-size:34px;font-weight:bold;fill:#E53935}}
.ring-sub{{font-size:12px;fill:#A9BAC9}}
input[type=range]{{width:100%;accent-color:#E53935;margin:8px 0 2px}}
.slider-out{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:12px}}
.slider-out .card{{min-height:0;text-align:center;align-items:center}}
.slider-out .big{{font-size:26px}}
@media(max-width:900px){{.clock-grid{{grid-template-columns:1fr}}.slider-out{{grid-template-columns:repeat(2,1fr)}}}}
footer{{color:#7E96AB;font-size:12px;line-height:1.6}}
footer .wrap{{padding-top:8px;padding-bottom:32px}}
@media(max-width:900px){{.cards{{grid-template-columns:repeat(2,1fr)}}.grid-2{{grid-template-columns:1fr}}}}
@media(max-width:640px){{
.wrap{{padding-left:14px;padding-right:14px}}
header h1{{font-size:24px}}
section{{padding:18px 16px}}
.card{{min-height:0}}
.row,.grid-2 .row{{grid-template-columns:1fr minmax(105px,150px);grid-template-areas:"lab lab" "track val";row-gap:3px;margin:10px 0}}
.lab{{text-align:left;font-weight:bold}}
}}
@media(max-width:460px){{.cards{{grid-template-columns:1fr}}}}
</style></head><body>
<header><div class="wrap"><h1>Road Accidents in India — Data + Law Analysis</h1>
<p class="byline">by Prasad Shilate</p>
<p>Official MoRTH data, connected with the Motor Vehicles Act sections behind each violation.</p>
<div class="pills"><span class="pill">2025 headline data</span><span class="pill">2018–2025 year trend</span><span class="pill">36 states &amp; UTs</span><span class="pill">Motor Vehicles Act sections</span><span class="pill">SQL · Python · Data Visualisation</span></div></div></header>
<main class="wrap">
<div class="cards">
<div class="card"><div class="big">5,03,945</div><div class="lab3">Accidents in India, 2025</div><div class="sub">Up 3.3% from 2024 (4,87,707)</div></div>
<div class="card"><div class="big">1,84,769</div><div class="lab3">Deaths in India, 2025</div><div class="sub">Highest on record — 506 deaths every day</div></div>
<div class="card"><div class="big">70.4%</div><div class="lab3">of 2025 deaths by over-speeding</div><div class="sub">1,30,134 deaths · Section 183</div></div>
<div class="card"><div class="big">59,161</div><div class="lab3">deaths with no helmet, 2025</div><div class="sub">32.0% of all deaths · Section 194D</div></div>
</div>

<section><h2>⏱️ 1 death every 2.84 minutes — the risk clock</h2>
<div class="clock-grid">
<div class="clock-box"><div class="lab2">Estimated deaths so far today</div>
<div id="counter">0</div>
<div class="lab2">Estimated deaths so far this year</div>
<div id="yearCounter">0</div></div>
<div class="clock-box"><div class="ring-wrap">
<svg class="ring" viewBox="0 0 160 160"><circle class="bg" cx="80" cy="80" r="68"></circle>
<circle class="fg" id="ringFg" cx="80" cy="80" r="68" stroke-dasharray="427.3" stroke-dashoffset="427.3"></circle>
<text class="ring-num" id="ringNum" x="80" y="82" text-anchor="middle">171</text>
<text class="ring-sub" x="80" y="104" text-anchor="middle">seconds</text></svg>
<div style="text-align:left;max-width:260px"><b>Your risk clock</b>
<p class="note" style="margin-top:6px">At the 2025 rate (506 deaths/day), one person dies on
Indian roads every <b>2.84 minutes (171 seconds)</b>. The ring counts down one such
interval, again and again.</p></div>
</div></div>
</div>
<p class="note">Live estimates from the 2025 average rate — not real-time counts.</p></section>

<section><h2>Deaths per year, 2018–2025</h2>
{bars(trend_rows)}
<h3>🎚️ Explore any year, 2018–2025</h3>
<input type="range" id="yearSlider" min="2018" max="2025" step="1" value="2025">
<div class="slider-out">
<div class="card"><div class="big" id="ysYear">2025</div><div class="sub">Year</div></div>
<div class="card"><div class="big" id="ysAcc">—</div><div class="sub">Accidents</div></div>
<div class="card"><div class="big" id="ysDeaths">—</div><div class="sub">Deaths</div></div>
<div class="card"><div class="big" id="ysSev">—</div><div class="sub">Severity (deaths/100 accidents)</div></div>
</div>
<p class="note" id="ysNote"></p>
<p class="note">The 2020–21 fall was the COVID lockdown period. Deaths in 2025 are 22.3%
higher than in 2019, the year fines were increased — so higher fines alone have not
reduced deaths. (2018–2025: one consistent MoRTH series.)</p></section>

<section><h2>What kills people? Causes of death, 2023 — with the law</h2>
{bars(cause_rows, "#5B9BD5")}
<p class="note">Over-speeding alone: 3,28,727 accidents and 1,17,682 deaths in 2023.
Mobile phone use is the most deadly violation per accident
(40.5 deaths per 100 accidents), then drunken driving (40.2). 2025 update: over-speeding deaths rose to 1,30,134 (70.4% of all deaths) and wrong-side driving killed 8,751 — the full 2025 violation table was not in the released reporting, so the chart above stays 2023.</p></section>

<section><h2>Collision types, 2025</h2>
<p>Hit from back (rear-end): <b>25.9%</b> of accidents, <b>23.9%</b> of deaths (44,114). Head-on collision: 19.2% of accidents, 18.9% of deaths (34,852). Hit from side: 17.5% of accidents. Hit and run: only 10.7% of accidents but <b>15.5%</b> of deaths — far deadlier than average.</p></section>

<section><h2>The law behind each violation (Motor Vehicles Act)</h2>
<div class="table-wrap"><table class="law"><tr><th>Violation</th><th>Section</th><th>Penalty (central Act)</th><th>Deaths 2023</th></tr>
<tr><td>Over-speeding</td><td>183</td><td>₹1,000–₹2,000 (light vehicle)</td><td>1,17,682</td></tr>
<tr><td>Wrong-side / lane indiscipline</td><td>184</td><td>₹1,000–₹5,000 and/or 6 months–1 year jail</td><td>9,432</td></tr>
<tr><td>Drunken driving</td><td>185</td><td>Up to ₹10,000 and/or up to 6 months jail (first offence)</td><td>3,674</td></tr>
<tr><td>Mobile phone while driving</td><td>184</td><td>₹1,000–₹5,000 and/or 6 months–1 year jail</td><td>2,884</td></tr>
<tr><td>Jumping red light</td><td>184</td><td>₹1,000–₹5,000 and/or 6 months–1 year jail</td><td>818</td></tr>
<tr><td>No helmet</td><td>129 / 194D</td><td>₹1,000 + 3-month licence disqualification</td><td>54,568</td></tr>
<tr><td>No seat belt</td><td>194B</td><td>₹1,000</td><td>16,025</td></tr>
<tr><td>Driving without licence</td><td>3 / 181</td><td>₹5,000 and/or up to 3 months jail</td><td>—</td></tr>
</table></div>
<p class="note">Central Act penalties; states may notify different compounding amounts.</p></section>

<section><h2>Most deaths by state, 2025 (top states reported)</h2>
{bars([("Uttar Pradesh",27205,"27,205"),("Tamil Nadu",18503,"18,503"),("Maharashtra",16030,"16,030"),("Madhya Pradesh",15976,"15,976"),("Karnataka",12343,"12,343")], "#E53935")}
<p class="note">Uttar Pradesh deaths jumped 12.8% in one year (24,118 in 2024 to 27,205 in 2025). Tamil Nadu has the most accidents (71,221 in 2025). Maharashtra is 3rd in deaths. Full 36-state 2025 table was not in the released reporting, so the severity ranking below stays 2024.</p></section>

<section><h2>State safety ranking — severity (deaths per 100 accidents), 2024</h2>
<p class="note">States with 1,000+ accidents only, so small states do not distort the rank.
India average: 36.3.</p>
<div class="grid-2">
<div><h3>Most dangerous per accident</h3>
{bars(sev_hi, scale_max=max(v for _, v, _ in sev_hi))}</div>
<div><h3>Safest per accident</h3>
{bars(sev_lo, "#43A047", scale_max=max(v for _, v, _ in sev_hi))}</div>
</div>
<p class="note">Bihar: 80.5 deaths per 100 accidents. Kerala: only 7.9 — Kerala reports many
accidents but far fewer deaths per accident.</p></section>

<section><h2>Maharashtra deep-dive</h2>
{bars(mh_rows, "#5B9BD5")}
<p class="note">2023: 35,243 accidents (6th in India), 15,366 deaths (3rd in India,
8.9% of all India deaths), severity 43.6 vs India 36.0.
2022→2024: accidents +8.2%, deaths +3.2%.<br>2025: 36,766 accidents, 16,030 deaths (3rd in India, 8.7% of India deaths), severity 43.6 vs India 36.7.</p></section>

<section><h2>Check your state (2022–2024)</h2>
<select id="stateSel"></select>
<div id="stateOut" class="table-wrap" style="margin-top:14px"></div></section>

<div class="grid-2">
<section><h2>💡 Lives we can save (what-if estimate)</h2>
<p>If no-helmet deaths were <b>halved</b>, about <b>29,580 lives/year</b> could be saved
(16.0% of all road deaths). If over-speeding deaths fell by just <b>10%</b>, about
<b>13,013 lives/year</b> could be saved.</p>
<p class="note">Simple arithmetic estimate from 2025 MoRTH counts — an indication of scale,
not a promise.</p></section>

<section><h2>🔮 2027 forecast (indicative)</h2>
<p>On the 2023–2025 trend, India could reach about <b>5,25,788 accidents</b> and
<b>1,96,096 deaths</b> in 2027 if nothing changes.</p>
<p class="note">Simple linear trend line — indicative only, not a prediction model.</p></section>
</div>

<section><h2>Who dies?</h2>
<p>Two-wheeler riders: <b>88,070 deaths, 47.7%</b> of all deaths (2025). Pedestrians: <b>37,681 (20.4%)</b>. No helmet: 59,161 deaths; no seat belt: 14,712. Age 18–45 was 66.4% of deaths in 2023 — mostly working-age people.
National Highways: 67,644 deaths (36.6%) on just ~2.1% of the road network; State Highways: 40,269 (21.8%);
other roads: 76,856 (41.6%).</p></section>
</main>
<footer><div class="wrap">Sources: MoRTH "Road Accidents in India 2025" (released Dec 2026; 2025 headline/highway/collision/helmet/top-state figures via PTI and news reporting of the report — official PDF not yet indexed) and "Road Accidents in India 2023" (violation table); Rajya Sabha Unstarred Question
No. 2989, Annexure-I (state-wise 2022–2024, MoRTH answer); MoRTH year series 2018–2025.
Severity = deaths per 100 accidents, computed from the same tables.
Per-lakh-population ranking is not shown because official projected-population figures
were not obtained — severity is used instead. Dashboard by Prasad Shilate.</div></footer>
<script>
const DATA = {state_json};
const TREND = {trend_json};
const INDIA_SEV = {{2022:36.5, 2023:36.0, 2024:36.3}};
const sel = document.getElementById('stateSel');
Object.keys(DATA).sort().forEach(s => {{
  const o = document.createElement('option'); o.value = s; o.textContent = s;
  if (s === 'Maharashtra') o.selected = true; sel.appendChild(o);
}});
function show() {{
  const rows = DATA[sel.value] || DATA['Maharashtra'];
  let h = '<table><tr><th>Year</th><th>Accidents</th><th>Deaths</th>' +
          '<th>Severity (deaths/100 accidents)</th><th>State vs India</th></tr>';
  rows.forEach(r => {{ const ind = INDIA_SEV[r[0]];
    const cmp = (r[3] === null || !ind) ? '—' :
      (r[3] > ind ? '▲ ' + (r[3]-ind).toFixed(1) + ' above India (' + ind + ')'
                  : '▼ ' + (ind-r[3]).toFixed(1) + ' below India (' + ind + ')');
    h += `<tr><td>${{r[0]}}</td><td>${{r[1].toLocaleString('en-IN')}}</td>` +
    `<td>${{r[2].toLocaleString('en-IN')}}</td><td>${{r[3] === null ? '—' : r[3]}}</td><td>${{cmp}}</td></tr>`; }});
  document.getElementById('stateOut').innerHTML = h + '</table>';
}}
sel.addEventListener('change', show); show();
// Deaths-so-far-today estimate: 506.2/day at 2025 rate
const RATE = 184769 / (365*86400);  // deaths per second, 2025 average (estimate)
function tick() {{
  const now = new Date();
  const secsToday = now.getHours()*3600 + now.getMinutes()*60 + now.getSeconds();
  const yearStart = new Date(now.getFullYear(), 0, 1);
  const secsYear = (now - yearStart) / 1000;
  document.getElementById('counter').textContent =
    Math.floor(secsToday * RATE).toLocaleString('en-IN');
  document.getElementById('yearCounter').textContent =
    Math.floor(secsYear * RATE).toLocaleString('en-IN');
  const INTERVAL = 171;  // seconds per death at 2025 rate
  const left = INTERVAL - (Math.floor(Date.now()/1000) % INTERVAL);
  document.getElementById('ringNum').textContent = left;
  document.getElementById('ringFg').style.strokeDashoffset =
    (427.3 * (1 - left / INTERVAL)).toFixed(1);
}}
tick(); setInterval(tick, 1000);
// Year slider
const slider = document.getElementById('yearSlider');
function showYear() {{
  const y = TREND[slider.value] || TREND['2025'];
  document.getElementById('ysYear').textContent = slider.value;
  document.getElementById('ysAcc').textContent = y[0].toLocaleString('en-IN');
  document.getElementById('ysDeaths').textContent = y[1].toLocaleString('en-IN');
  document.getElementById('ysSev').textContent = y[2];
  document.getElementById('ysNote').textContent =
    (slider.value === '2020' || slider.value === '2021')
      ? 'COVID lockdown period — the fall is not because of the 2019 fine increase.'
      : (slider.value === '2019' ? 'Fines increased in September 2019.'
      : (slider.value === '2025' ? 'Highest deaths on record. 506 deaths per day.' : ''));
}}
slider.addEventListener('input', showYear); showYear();
</script></body></html>"""

with open("dashboard/road-accidents-dashboard.html", "w") as f:
    f.write(html)
print("Dashboard written:", len(html), "bytes")
