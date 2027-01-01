# India Road Accidents Monitoring & Analytics Dashboard (Power BI)

Interactive 6-page **Microsoft Power BI** dashboard and mini project report analyzing **163,271 road accident records** across **50 Indian cities**, **19 States/UTs**, and **5 regions** (2023–2024).

> Data Visualization Lab (`BAIL504`) • Semester V • Dept. of CS&E (Data Science), Adichunchanagiri Institute of Technology, Chikkamagaluru (VTU)

---

## Key Highlights (2023–2024)
- **Total Accidents:** `163,271` (2023: `81,144` | 2024: `82,127`, **+1.2% YoY**)
- **Human Toll:** **`34,441` killed**, **`148,532` injured** (`182,973` total casualties; **`18.9%`** fatal accident rate)
- **North vs. South Paradox:** South India records **42.0%** of crashes (`68,519`), yet North India has **2.8×** the fatality rate (**33.2% vs. 11.9%**) and more total deaths (`11,445` vs. `9,039`)
- **City Extremes:** **Delhi** leads in volume (`11,491` crashes, `3,008` killed); **Ludhiana (`70.4%`)**, **Amritsar (`64.3%`)**, **Asansol Durgapur (`60.7%`)**, and **Jamshedpur (`60.7%`)** are over **10×** deadlier per crash than **Kochi (`5.3%`)**
- **Peak Window:** **17:00–19:00** accounts for **21.7%** of accidents; **18:00** peaks at `12,525` crashes
- **Primary Drivers:** **Over-speeding** causes **68.6%** of crashes; **Two-Wheelers (`49.9%`)** and **Pedestrians (`27.2%`)** account for **77.1%** of victims

---

## Repository Structure

| Path | Description |
| :--- | :--- |
| `RoadAccidentsDashboard_v2.pbip` | Power BI Project entry point (TMDL + PBIR format) |
| `RoadAccidentsDashboard_v2.SemanticModel/` | Star-schema model (`Fact_Accidents`, `Dim_City`, `Dim_Date`, `Dim_Hour`, `_Measures` — 35 DAX measures) |
| `RoadAccidentsDashboard_v2.Report/` | 6-page report layout with 75 visuals & custom theme |
| `RoadSafetyTheme_v2.json` | Custom Navy / Crimson / Amber / Teal Power BI theme |
| `data/DV Data Set.csv` | Source dataset (163,271 rows × 14 columns, 2023–2024) |
| `preview/dashboard_preview.html` | Offline interactive HTML dashboard preview |
| `report/India_Road_Accidents_Mini_Project_Report.pdf` | Complete 27-page VTU/AIT mini project report |
| `scripts/` | Python build, validation, and report generation scripts |
| `POWER_BI_GUIDE_v2.md` | Setup guide, model notes, and usage instructions |

---

## How to Open in Power BI Desktop
1. Open **`RoadAccidentsDashboard_v2.pbip`** in **Power BI Desktop**.
2. Go to **Home → Transform data → Edit parameters** and set `DataFilePath` to your local path for `data/DV Data Set.csv`.
3. Click **Close & Apply** → **Refresh** to load all 163,271 rows.
4. For the **India Map** on Page 2, enable **File → Options → Global → Security → Use Map and Filled Map visuals** and restart Power BI Desktop.
5. *(Optional)* Export as a standalone `.pbix` via **File → Save As → Power BI file (`.pbix`)**.
