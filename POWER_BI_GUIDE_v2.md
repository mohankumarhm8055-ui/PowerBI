# India Road Accidents Analytics **v2** — Upgrade Guide

This upgraded **v2** edition is saved alongside your original project so nothing you already opened is overwritten.

---

## What's New in v2 (vs v1)

### 1. All Visual Fixes Baked In Automatically
- **Severity Colors Fixed Permanently:** `Fatal` = **Red (`#C0392B`)**, `Injury` = **Amber (`#D97706`)**, `No Injury` = **Slate Gray (`#64748B`)** across the Donut, Hour-of-Day, and Cause × Severity charts.
- **KPI Cards Cleaned:** Duplicate bottom category labels turned **OFF**, crisp `20pt` callout numbers, drop shadows.
- **Unclipped Slicers:** Increased slicer height from `52px` → `60px` so dropdown borders fit cleanly.
- **Data Labels ON** across Cause, Road Type, Outcome, State, Season, and Casualty Group charts.

### 2. New Engineered Fields & Star Schema Dimension
- **New `Dim_City` Dimension (50 Cities):** Mapped to **19 States/UTs**, **5 Regions** (`North`, `South`, `West`, `Central`, `East`), **City Tier** (`Tier-1 Metro` vs `Tier-2`), **City Safety Tier** (`Critical ≥40%`, `High Risk 20–39%`, `Moderate 10–19%`, `Low Lethality <10%`), and exact **Latitude / Longitude** coordinates for the India Map.
- **New `Fact_Accidents` Calculated Columns:**
  - `Accident Outcome` (*Fatal + Injury*, *Fatal Only*, *Injury Only*, *No Injury*)
  - `Fatality Group` (*Multi-Fatal 2+*, *Single Fatal 1*, *Non-Fatal 0*)
  - `Casualty Group` (*None 0*, *Single 1*, *Multiple 2–4*, *Mass Casualty 5+*)
  - `Risk Score` (`Killed × 10 + Injured × 2`)
- **New `Dim_Date` & `Dim_Hour` Columns:** Indian **`Season`** (*Winter*, *Summer*, *Monsoon*, *Post-Monsoon*) and **`DayNight`** (*Daytime 06–17h* vs *Nighttime 18–05h*).
- **35 DAX Measures** (up from 23), including **`Fatality Index vs India`**, **`Multi-Fatal Accidents`**, **`Mass Casualty Accidents`**, **`Avg Risk Index`**, **`Killed per 100 Accidents`**, **`Nighttime Share %`**, **`Fatality Color`**, and **`Dynamic Executive Insight`** (auto-updating narrative!).

### 3. Six Innovative Dashboard Pages (`1280 × 720`)
1. **Executive Overview** — Upgraded KPIs, Monthly Trend, Severity Donut (Red/Amber/Slate), Cause, Road Type & **Accident Outcome**.
2. **India Map & Regions** — **Interactive Bubble Map of India** (`Latitude`/`Longitude`, size = Killed, legend = Safety Tier), **Region Volume vs Fatality Rate % Combo Chart**, and **State/UT Fatality Rate % Ranking**.
3. **City Scorecard** — Full 50-city benchmark with `State`, `Region`, `Fatality Index vs India`, `Multi-Fatal (2+)`, and `Avg Risk Index`.
4. **Time & Seasons** — Hour × Severity stacked columns (Red/Amber/Slate), **Indian Season Breakdown**, **Day vs Night Donut**, YoY Monthly Trend, and Day × Time Band Matrix.
5. **Risk Factors & Users** — **Road User Volume vs Fatality Rate % Combo Chart**, **Weather Combo Chart**, Cause × Severity 100% stacked bar (Red/Amber/Slate), **Casualty Severity Distribution**, and Junction × Congestion Matrix.
6. **AI Explorer** — **Auto-generated `Dynamic Executive Insight` banner** (reacts live to every slicer!) + **AI Decomposition Tree** (click `+` to drill into `Total Killed` by Region → State → City → Cause → Road User → Road Type → TimeBand → Season → Weather) + High-Risk Cause × Road User × Road Type table.

---

## Quick Start
1. Double-click **`RoadAccidentsDashboard_v2.pbip`** in `Downloads\RoadAccidentsDashboard_v2\`.
2. Click **Refresh** on the **Home** ribbon to load all 163,271 rows from `C:\Users\GIRISH K B\Downloads\DV Data Set.csv`.
3. **For the India Map (Page 2):** If Power BI asks to enable maps, go to **File → Options and settings → Options → Global → Security → Check "Use Map and Filled Map visuals"** → click **OK**.
4. **For the AI Decomposition Tree (Page 6):** Click the **`+`** icon next to `Total Killed` and choose any dimension (or select **High value** for AI-guided root-cause discovery!).
5. **Save as `.pbix`:** **File → Save As → Power BI file (`.pbix`)**.

---

## Headline New Insights Discovered in v2
- **North vs South Paradox:** South India records **42.0% of all accidents** (68,519), more than double North India (30,774) — yet **North India has 2.8× the fatality rate (33.2% vs 11.9%)** and **more total deaths (11,445 vs 9,039)**!
- **Top Lethal States:** **Punjab (69.2%)**, **Jharkhand (60.2%)**, **Bihar (50.4%)**, and **Uttar Pradesh (38.5%, 6,718 deaths)**.
- **Severe Events:** **2,965 multi-fatal accidents** (2+ killed) and **3,838 mass-casualty accidents** (5+ total casualties).
- **Day vs Night:** **60.8%** occur during daytime (06–17h; 99,342) and **39.2%** during nighttime (18–05h; 63,929).
