import base64
import os
import html as html_mod

OUT_DIR = r"C:\Users\GIRISH K B\.gemini\antigravity\scratch\report-gen"
ASSETS = os.path.join(OUT_DIR, "assets")
UPLOADS = r"C:\Users\GIRISH K B\.gemini\antigravity\brain\bb8e124f-8d1d-45ff-b12e-83f65a3ceb9d\.user_uploaded"

def img_uri(path):
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else "png"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/{mime};base64,{b64}"

LOGO_VTU = img_uri(os.path.join(ASSETS, "img_37_193x193.jpg"))
LOGO_AIT = img_uri(os.path.join(ASSETS, "img_146_276x282.jpg"))
LOGO_DS  = img_uri(os.path.join(ASSETS, "img_47_306x312.jpg"))

SHOT_P1 = img_uri(os.path.join(UPLOADS, "media_1798718354594_d0c4c120.jpg"))
SHOT_P2 = img_uri(os.path.join(UPLOADS, "media_1798718362830_58c75598.jpg"))
SHOT_P3 = img_uri(os.path.join(UPLOADS, "media_1798718374229_2d87bdc1.jpg"))
SHOT_P4 = img_uri(os.path.join(UPLOADS, "media_1798718401092_7662be4b.jpg"))
SHOT_P5 = img_uri(os.path.join(UPLOADS, "media_1798718414617_9c52413d.jpg"))
SHOT_P6 = img_uri(os.path.join(UPLOADS, "media_1798718426394_305dc8ae.jpg"))

REPORT_TITLE = "INDIA ROAD ACCIDENTS MONITORING AND ANALYTICS DASHBOARD USING POWER BI"
HEADER_TITLE = "Mini Project Report: India Road Accidents Monitoring and Analytics Dashboard using Power BI"

# Exact student details provided by the user (note: duplicate USN 4AI24CD011 flagged in chat reply)
STUDENTS = [
    ("Girish K B", "4AI24CD011"),
    ("Mohan Kumar H M", "4AI24CD011"),
    ("Pavan Kumar K", "4AI24CD011"),
    ("Vijaya P S", "4AI24CD405"),
]

# ---------------------------------------------------------------------------
# Crisp vector SVG diagrams (matching reference report style)
# ---------------------------------------------------------------------------
SVG_METHODOLOGY = """
<svg viewBox="0 0 700 112" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;margin:8px 0 4px;">
  <defs>
    <marker id="ar1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/>
    </marker>
    <marker id="arBack" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>
  <g font-family="Times New Roman, serif" text-anchor="middle">
    <text x="56" y="13" font-size="8.5" fill="#475569">Phase 1</text>
    <rect x="6" y="20" width="100" height="52" rx="4" fill="#DCE6F5" stroke="#0F2942" stroke-width="1.2"/>
    <text x="56" y="42" font-size="9" font-weight="bold" fill="#0F2942">Requirement</text>
    <text x="56" y="53" font-size="9" font-weight="bold" fill="#0F2942">&amp; Problem</text>
    <text x="56" y="64" font-size="9" font-weight="bold" fill="#0F2942">Analysis</text>

    <line x1="106" y1="46" x2="122" y2="46" stroke="#334155" stroke-width="1.2" marker-end="url(#ar1)"/>

    <text x="174" y="13" font-size="8.5" fill="#475569">Phase 2</text>
    <rect x="124" y="20" width="100" height="52" rx="4" fill="#E0F2F1" stroke="#0D9488" stroke-width="1.2"/>
    <text x="174" y="42" font-size="9" font-weight="bold" fill="#0F2942">Dataset Audit</text>
    <text x="174" y="53" font-size="9" font-weight="bold" fill="#0F2942">&amp; Power Query</text>
    <text x="174" y="64" font-size="9" font-weight="bold" fill="#0F2942">Preparation</text>

    <line x1="224" y1="46" x2="240" y2="46" stroke="#334155" stroke-width="1.2" marker-end="url(#ar1)"/>

    <text x="292" y="13" font-size="8.5" fill="#475569">Phase 3</text>
    <rect x="242" y="20" width="100" height="52" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="1.2"/>
    <text x="292" y="42" font-size="9" font-weight="bold" fill="#0F2942">Star-Schema</text>
    <text x="292" y="53" font-size="9" font-weight="bold" fill="#0F2942">Model &amp;</text>
    <text x="292" y="64" font-size="9" font-weight="bold" fill="#0F2942">Dim Tables</text>

    <line x1="342" y1="46" x2="358" y2="46" stroke="#334155" stroke-width="1.2" marker-end="url(#ar1)"/>

    <text x="410" y="13" font-size="8.5" fill="#475569">Phase 4</text>
    <rect x="360" y="20" width="100" height="52" rx="4" fill="#FEE2E2" stroke="#C0392B" stroke-width="1.2"/>
    <text x="410" y="42" font-size="9" font-weight="bold" fill="#0F2942">DAX Measures</text>
    <text x="410" y="53" font-size="9" font-weight="bold" fill="#0F2942">&amp; Risk Score</text>
    <text x="410" y="64" font-size="9" font-weight="bold" fill="#0F2942">Formulation</text>

    <line x1="460" y1="46" x2="476" y2="46" stroke="#334155" stroke-width="1.2" marker-end="url(#ar1)"/>

    <text x="528" y="13" font-size="8.5" fill="#475569">Phase 5</text>
    <rect x="478" y="20" width="100" height="52" rx="4" fill="#DBEAFE" stroke="#2563EB" stroke-width="1.2"/>
    <text x="528" y="42" font-size="9" font-weight="bold" fill="#0F2942">6-Page Report</text>
    <text x="528" y="53" font-size="9" font-weight="bold" fill="#0F2942">&amp; Custom</text>
    <text x="528" y="64" font-size="9" font-weight="bold" fill="#0F2942">Visual Theme</text>

    <line x1="578" y1="46" x2="594" y2="46" stroke="#334155" stroke-width="1.2" marker-end="url(#ar1)"/>

    <text x="646" y="13" font-size="8.5" fill="#475569">Phase 6</text>
    <rect x="596" y="20" width="98" height="52" rx="4" fill="#E2E8F0" stroke="#0F2942" stroke-width="1.2"/>
    <text x="645" y="42" font-size="9" font-weight="bold" fill="#0F2942">Validation,</text>
    <text x="645" y="53" font-size="9" font-weight="bold" fill="#0F2942">Testing &amp;</text>
    <text x="645" y="64" font-size="9" font-weight="bold" fill="#0F2942">Documentation</text>

    <path d="M 645 72 L 645 92 L 56 92 L 56 76" fill="none" stroke="#475569" stroke-width="1.1" stroke-dasharray="4,3" marker-end="url(#arBack)"/>
    <text x="350" y="106" font-size="8.5" font-style="italic" fill="#334155">Iterate: feedback, visual refinement and validation against source CSV</text>
  </g>
</svg>
"""

SVG_ARCH = """
<svg viewBox="0 0 680 185" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;margin:8px 0 4px;">
  <defs>
    <marker id="ar2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F2942"/>
    </marker>
  </defs>
  <g font-family="Times New Roman, serif" text-anchor="middle">
    <!-- Source CSV -->
    <rect x="14" y="20" width="142" height="64" rx="5" fill="#DCE6F5" stroke="#0F2942" stroke-width="1.3"/>
    <text x="85" y="42" font-size="9.5" font-weight="bold" fill="#0F2942">Source CSV Dataset</text>
    <text x="85" y="56" font-size="8.5" fill="#1E293B">DV Data Set.csv</text>
    <text x="85" y="69" font-size="8" fill="#475569">163,271 rows • 14 cols</text>

    <!-- Arrow 1 -->
    <line x1="156" y1="52" x2="188" y2="52" stroke="#0F2942" stroke-width="1.3" marker-end="url(#ar2)"/>
    <text x="172" y="44" font-size="7.5" fill="#475569">Import</text>

    <!-- Power Query -->
    <rect x="190" y="20" width="148" height="64" rx="5" fill="#E0F2F1" stroke="#0D9488" stroke-width="1.3"/>
    <text x="264" y="40" font-size="9.5" font-weight="bold" fill="#0F2942">Power Query (M)</text>
    <text x="264" y="53" font-size="8.2" fill="#1E293B">Parameter: DataFilePath</text>
    <text x="264" y="65" font-size="8" fill="#475569">Type cast, Trim text,</text>
    <text x="264" y="76" font-size="8" fill="#475569">Add Severity Order</text>

    <!-- Arrow 2 -->
    <line x1="338" y1="52" x2="370" y2="52" stroke="#0F2942" stroke-width="1.3" marker-end="url(#ar2)"/>
    <text x="354" y="44" font-size="7.5" fill="#475569">Load</text>

    <!-- Semantic Model -->
    <rect x="372" y="14" width="150" height="76" rx="5" fill="#FEF3C7" stroke="#D97706" stroke-width="1.3"/>
    <text x="447" y="34" font-size="9.5" font-weight="bold" fill="#0F2942">VertiPaq Semantic Model</text>
    <text x="447" y="47" font-size="8.2" fill="#1E293B">TMDL Star Schema (5 tables)</text>
    <text x="447" y="60" font-size="8" fill="#475569">35 DAX Measures + Calc Cols</text>
    <text x="447" y="72" font-size="8" fill="#475569">1:* relationships</text>
    <text x="447" y="83" font-size="7.6" fill="#92400E">(Fact ↔ City, Date, Hour)</text>

    <!-- Arrow 3 -->
    <line x1="522" y1="52" x2="550" y2="52" stroke="#0F2942" stroke-width="1.3" marker-end="url(#ar2)"/>

    <!-- Report Layer -->
    <rect x="552" y="20" width="116" height="64" rx="5" fill="#0F2942" stroke="#0F2942" stroke-width="1.3"/>
    <text x="610" y="40" font-size="9.5" font-weight="bold" fill="#FFFFFF">Power BI Report</text>
    <text x="610" y="53" font-size="8.2" fill="#E2E8F0">PBIR • 6 Pages</text>
    <text x="610" y="65" font-size="8" fill="#CBD5E1">75 Visuals • Map</text>
    <text x="610" y="76" font-size="8" fill="#CBD5E1">AI Decomp. Tree</text>

    <!-- Bottom Enrichment & Theme row -->
    <rect x="92" y="114" width="218" height="48" rx="4" fill="#F8FAFC" stroke="#64748B" stroke-width="1.1" stroke-dasharray="3,2"/>
    <text x="201" y="132" font-size="8.8" font-weight="bold" fill="#0F2942">Calculated Enrichment Tables</text>
    <text x="201" y="145" font-size="8" fill="#475569">Dim_City (50 cities, State, Region, Lat/Lon)</text>
    <text x="201" y="156" font-size="8" fill="#475569">Dim_Date (731 days, Season) • Dim_Hour (0–23)</text>
    <line x1="310" y1="138" x2="410" y2="138" stroke="#64748B" stroke-width="1.1"/>
    <line x1="410" y1="138" x2="410" y2="92" stroke="#64748B" stroke-width="1.1" marker-end="url(#ar2)"/>

    <rect x="442" y="114" width="220" height="48" rx="4" fill="#F8FAFC" stroke="#64748B" stroke-width="1.1"/>
    <text x="552" y="132" font-size="8.8" font-weight="bold" fill="#0F2942">Theme &amp; Delivery Package</text>
    <text x="552" y="145" font-size="8" fill="#475569">RoadSafetyTheme_v2.json (Navy/Red/Amber/Teal)</text>
    <text x="552" y="156" font-size="8" fill="#475569">Exported as road accident.pbip / .pbix</text>
    <line x1="610" y1="114" x2="610" y2="86" stroke="#64748B" stroke-width="1.1" marker-end="url(#ar2)"/>

    <text x="340" y="178" font-size="8" font-style="italic" fill="#475569">Local Import Mode Architecture — Zero External Server Dependency • Sub-second Cross-Filtering</text>
  </g>
</svg>
"""

SVG_STAR = """
<svg viewBox="0 0 680 215" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;margin:6px 0 4px;">
  <g font-family="Times New Roman, serif">
    <!-- Dim_City (Top Left) -->
    <rect x="14" y="12" width="182" height="90" rx="3" fill="#FFFFFF" stroke="#0F2942" stroke-width="1.2"/>
    <rect x="14" y="12" width="182" height="19" rx="2" fill="#0F2942"/>
    <text x="105" y="25" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">Dim_City (50 rows)</text>
    <text x="22" y="43" font-size="8" fill="#0F2942"><tspan font-weight="bold">PK</tspan> City (Key)</text>
    <text x="22" y="55" font-size="8" fill="#334155">State (19 States/UTs)</text>
    <text x="22" y="67" font-size="8" fill="#334155">Region (5 Zones) • Country</text>
    <text x="22" y="79" font-size="8" fill="#334155">City Tier • City Safety Tier</text>
    <text x="22" y="91" font-size="8" fill="#334155">Latitude • Longitude</text>

    <!-- Dim_Date (Bottom Left) -->
    <rect x="14" y="116" width="182" height="90" rx="3" fill="#FFFFFF" stroke="#0D9488" stroke-width="1.2"/>
    <rect x="14" y="116" width="182" height="19" rx="2" fill="#0D9488"/>
    <text x="105" y="129" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">Dim_Date (731 rows)</text>
    <text x="22" y="147" font-size="8" fill="#0F2942"><tspan font-weight="bold">PK</tspan> Date (2023-01-01 to 2024-12-31)</text>
    <text x="22" y="159" font-size="8" fill="#334155">Year • Quarter • MonthNum</text>
    <text x="22" y="171" font-size="8" fill="#334155">MonthName • MonthYear (Sorted)</text>
    <text x="22" y="183" font-size="8" fill="#334155">DayName • DayType (Wkday/Wkend)</text>
    <text x="22" y="195" font-size="8" fill="#334155">Season • SeasonSort (Indian)</text>

    <!-- Fact_Accidents (Center) -->
    <rect x="242" y="18" width="196" height="184" rx="3" fill="#FFFBEB" stroke="#B45309" stroke-width="1.5"/>
    <rect x="242" y="18" width="196" height="21" rx="2" fill="#92400E"/>
    <text x="340" y="32" font-size="9.2" font-weight="bold" fill="#FFFFFF" text-anchor="middle">Fact_Accidents (163,271 rows)</text>
    <text x="250" y="51" font-size="8" fill="#0F2942"><tspan font-weight="bold">PK</tspan> Accident ID</text>
    <text x="250" y="63" font-size="8" fill="#0F2942"><tspan font-weight="bold">FK</tspan> Date → Dim_Date[Date]</text>
    <text x="250" y="75" font-size="8" fill="#0F2942"><tspan font-weight="bold">FK</tspan> Hour → Dim_Hour[Hour]</text>
    <text x="250" y="87" font-size="8" fill="#0F2942"><tspan font-weight="bold">FK</tspan> City → Dim_City[City]</text>
    <line x1="248" y1="93" x2="432" y2="93" stroke="#D97706" stroke-width="0.7"/>
    <text x="250" y="105" font-size="8" fill="#334155">Time • Road Type • Junction Type</text>
    <text x="250" y="117" font-size="8" fill="#334155">Weather • Traffic Congestion</text>
    <text x="250" y="129" font-size="8" fill="#334155">Cause • Road User • Severity</text>
    <text x="250" y="141" font-size="8" fill="#334155">Severity Order (Power Query M)</text>
    <text x="250" y="153" font-size="8" fill="#334155">Killed • Injured • Casualties</text>
    <line x1="248" y1="159" x2="432" y2="159" stroke="#D97706" stroke-width="0.7"/>
    <text x="250" y="171" font-size="8" fill="#92400E">Accident Outcome • Fatality Group</text>
    <text x="250" y="183" font-size="8" fill="#92400E">Casualty Group • Casualty Sort</text>
    <text x="250" y="195" font-size="8" fill="#92400E">Risk Score (10×Killed + 2×Injured)</text>

    <!-- Dim_Hour (Top Right) -->
    <rect x="484" y="12" width="182" height="90" rx="3" fill="#FFFFFF" stroke="#2563EB" stroke-width="1.2"/>
    <rect x="484" y="12" width="182" height="19" rx="2" fill="#2563EB"/>
    <text x="575" y="25" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">Dim_Hour (24 rows)</text>
    <text x="492" y="43" font-size="8" fill="#0F2942"><tspan font-weight="bold">PK</tspan> Hour (0–23)</text>
    <text x="492" y="55" font-size="8" fill="#334155">HourLabel (00:00 – 23:00)</text>
    <text x="492" y="67" font-size="8" fill="#334155">TimeBand • TimeBandSort</text>
    <text x="492" y="79" font-size="8" fill="#334155">DayNight (06–17h / 18–05h)</text>
    <text x="492" y="91" font-size="8" fill="#334155">IsPeakHour (17–19h)</text>

    <!-- _Measures (Bottom Right) -->
    <rect x="484" y="116" width="182" height="90" rx="3" fill="#FFFFFF" stroke="#64748B" stroke-width="1.2" stroke-dasharray="4,2"/>
    <rect x="484" y="116" width="182" height="19" rx="2" fill="#475569"/>
    <text x="575" y="129" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">_Measures (35 DAX Measures)</text>
    <text x="492" y="146" font-size="7.9" fill="#334155">• Core KPIs (7) • Severe (4)</text>
    <text x="492" y="158" font-size="7.9" fill="#334155">• Rates &amp; Ratios (7)</text>
    <text x="492" y="170" font-size="7.9" fill="#334155">• Geography &amp; Time (10)</text>
    <text x="492" y="182" font-size="7.9" fill="#334155">• Risk &amp; Users (3) • YoY (1)</text>
    <text x="492" y="194" font-size="7.9" fill="#334155">• Dynamic Narratives (3)</text>

    <!-- Relationship Connectors -->
    <line x1="196" y1="60" x2="242" y2="82" stroke="#0F2942" stroke-width="1.3"/>
    <text x="205" y="57" font-size="8" font-weight="bold" fill="#0F2942">1</text>
    <text x="232" y="79" font-size="9" font-weight="bold" fill="#0F2942">*</text>

    <line x1="196" y1="158" x2="242" y2="112" stroke="#0D9488" stroke-width="1.3"/>
    <text x="205" y="154" font-size="8" font-weight="bold" fill="#0D9488">1</text>
    <text x="232" y="110" font-size="9" font-weight="bold" fill="#0D9488">*</text>

    <line x1="484" y1="58" x2="438" y2="74" stroke="#2563EB" stroke-width="1.3"/>
    <text x="472" y="54" font-size="8" font-weight="bold" fill="#2563EB">1</text>
    <text x="444" y="72" font-size="9" font-weight="bold" fill="#2563EB">*</text>
  </g>
</svg>
"""

SVG_WIREFRAME = """
<svg viewBox="0 0 640 225" xmlns="http://www.w3.org/2000/svg" style="width:94%;height:auto;display:block;margin:6px auto 4px;">
  <g font-family="Times New Roman, serif" text-anchor="middle">
    <rect x="4" y="4" width="632" height="217" rx="5" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.2"/>
    <!-- Header Banner -->
    <rect x="10" y="10" width="620" height="26" rx="2" fill="#0F2942"/>
    <text x="20" y="26" font-size="9.5" font-weight="bold" fill="#FFFFFF" text-anchor="start">PAGE HEADER BAR  |  Title &amp; Summary Context Strip (1280 × 62 px)</text>
    <!-- Slicers Row -->
    <rect x="10" y="42" width="149" height="22" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="84.5" y="56" font-size="8" fill="#475569">Slicer: Year</text>
    <rect x="167" y="42" width="149" height="22" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="241.5" y="56" font-size="8" fill="#475569">Slicer: Region</text>
    <rect x="324" y="42" width="149" height="22" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="398.5" y="56" font-size="8" fill="#475569">Slicer: Severity</text>
    <rect x="481" y="42" width="149" height="22" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="555.5" y="56" font-size="8" fill="#475569">Slicer: Road Type</text>
    <!-- KPI Cards Row -->
    <rect x="10" y="70" width="118" height="30" rx="3" fill="#FFFFFF" stroke="#0F2942" stroke-width="1"/>
    <text x="69" y="88" font-size="8" font-weight="bold" fill="#0F2942">KPI: Total Acc.</text>
    <rect x="135" y="70" width="118" height="30" rx="3" fill="#FFFFFF" stroke="#C0392B" stroke-width="1"/>
    <text x="194" y="88" font-size="8" font-weight="bold" fill="#C0392B">KPI: Fatal Acc.</text>
    <rect x="261" y="70" width="118" height="30" rx="3" fill="#FFFFFF" stroke="#991B1B" stroke-width="1"/>
    <text x="320" y="88" font-size="8" font-weight="bold" fill="#991B1B">KPI: Total Killed</text>
    <rect x="387" y="70" width="118" height="30" rx="3" fill="#FFFFFF" stroke="#D97706" stroke-width="1"/>
    <text x="446" y="88" font-size="8" font-weight="bold" fill="#D97706">KPI: Total Injured</text>
    <rect x="512" y="70" width="118" height="30" rx="3" fill="#FFFFFF" stroke="#0D9488" stroke-width="1"/>
    <text x="571" y="88" font-size="8" font-weight="bold" fill="#0D9488">KPI: Fatality %</text>
    <!-- Middle Visuals -->
    <rect x="10" y="106" width="398" height="53" rx="3" fill="#DCE6F5" stroke="#0F2942"/>
    <text x="209" y="130" font-size="8.8" font-weight="bold" fill="#0F2942">Line Chart: Monthly Accident Trend</text>
    <text x="209" y="143" font-size="7.8" fill="#334155">(2023–2024 • Sorted by MonthYearSort)</text>
    <rect x="415" y="106" width="215" height="53" rx="3" fill="#FEE2E2" stroke="#C0392B"/>
    <text x="522.5" y="130" font-size="8.8" font-weight="bold" fill="#991B1B">Donut: Accidents by Severity</text>
    <text x="522.5" y="143" font-size="7.8" fill="#475569">(Fatal / Injury / No Injury)</text>
    <!-- Bottom Visuals -->
    <rect x="10" y="165" width="212" height="50" rx="3" fill="#FEF3C7" stroke="#D97706"/>
    <text x="116" y="193" font-size="8.5" font-weight="bold" fill="#92400E">Bar: Primary Cause</text>
    <rect x="229" y="165" width="197" height="50" rx="3" fill="#E0F2F1" stroke="#0D9488"/>
    <text x="327.5" y="193" font-size="8.5" font-weight="bold" fill="#115E59">Bar: Road Type</text>
    <rect x="433" y="165" width="197" height="50" rx="3" fill="#E2E8F0" stroke="#475569"/>
    <text x="531.5" y="193" font-size="8.5" font-weight="bold" fill="#1E293B">Bar: Accident Outcome</text>
  </g>
</svg>
"""

# 3-panel SVG Summary Insights chart (matching FinPay Figure 4.6 style!)
SVG_INSIGHTS = """
<svg viewBox="0 0 690 198" xmlns="http://www.w3.org/2000/svg" style="width:88%;height:auto;display:block;margin:4px auto 2px;">
  <g font-family="Times New Roman, serif">
    <!-- Panel (a): Road User Share Donut -->
    <text x="108" y="14" font-size="8.8" font-weight="bold" fill="#0F2942" text-anchor="middle">(a) Share by Road User (%)</text>
    <g transform="translate(108,82)">
      <!-- Two-Wheelers 49.9%, Pedestrians 27.2%, Cars/LMV 7.7%, Others 15.2% -->
      <circle r="44" cx="0" cy="0" fill="none" stroke="#0F2942" stroke-width="19" stroke-dasharray="137.9 276.5" transform="rotate(-90)"/>
      <circle r="44" cx="0" cy="0" fill="none" stroke="#C0392B" stroke-width="19" stroke-dasharray="75.2 276.5" transform="rotate(89.6)"/>
      <circle r="44" cx="0" cy="0" fill="none" stroke="#D97706" stroke-width="19" stroke-dasharray="21.3 276.5" transform="rotate(187.5)"/>
      <circle r="44" cx="0" cy="0" fill="none" stroke="#64748B" stroke-width="19" stroke-dasharray="42.0 276.5" transform="rotate(215.2)"/>
      <text y="3" font-size="9" font-weight="bold" fill="#0F2942" text-anchor="middle">163.3K</text>
    </g>
    <g font-size="7.6" fill="#1E293B">
      <rect x="28" y="145" width="7" height="7" fill="#0F2942"/><text x="38" y="151">Two-Wheelers 49.9%</text>
      <rect x="116" y="145" width="7" height="7" fill="#C0392B"/><text x="126" y="151">Pedestrians 27.2%</text>
      <rect x="28" y="159" width="7" height="7" fill="#D97706"/><text x="38" y="165">Cars/LMVs 7.7%</text>
      <rect x="116" y="159" width="7" height="7" fill="#64748B"/><text x="126" y="165">All Others 15.2%</text>
    </g>

    <!-- Panel (b): Top Lethal States (%) Horizontal Bars -->
    <text x="348" y="14" font-size="8.8" font-weight="bold" fill="#0F2942" text-anchor="middle">(b) Highest Fatality Rate States (%)</text>
    <g font-size="7.6" fill="#1E293B">
      <text x="275" y="42" text-anchor="end">Punjab</text><rect x="280" y="34" width="125" height="11" fill="#C0392B"/><text x="409" y="42" font-weight="bold">69.2%</text>
      <text x="275" y="61" text-anchor="end">Jharkhand</text><rect x="280" y="53" width="109" height="11" fill="#C0392B"/><text x="393" y="61" font-weight="bold">60.2%</text>
      <text x="275" y="80" text-anchor="end">Bihar</text><rect x="280" y="72" width="91" height="11" fill="#D97706"/><text x="375" y="80" font-weight="bold">50.4%</text>
      <text x="275" y="99" text-anchor="end">Uttar Pradesh</text><rect x="280" y="91" width="70" height="11" fill="#0F2942"/><text x="354" y="99" font-weight="bold">38.5%</text>
      <text x="275" y="118" text-anchor="end">Haryana</text><rect x="280" y="110" width="69" height="11" fill="#0F2942"/><text x="353" y="118" font-weight="bold">38.4%</text>
      <text x="275" y="137" text-anchor="end">Chandigarh</text><rect x="280" y="129" width="66" height="11" fill="#2563EB"/><text x="350" y="137" font-weight="bold">36.5%</text>
      <text x="275" y="156" text-anchor="end">Kerala (Low)</text><rect x="280" y="148" width="12" height="11" fill="#0D9488"/><text x="296" y="156" font-weight="bold">6.7%</text>
      <line x1="280" y1="28" x2="280" y2="165" stroke="#475569" stroke-width="0.8"/>
    </g>

    <!-- Panel (c): Regional Volume vs Fatality -->
    <text x="572" y="14" font-size="8.8" font-weight="bold" fill="#0F2942" text-anchor="middle">(c) Region Fatality Rate (%)</text>
    <g font-size="7.6" fill="#1E293B" text-anchor="middle">
      <line x1="472" y1="150" x2="676" y2="150" stroke="#475569" stroke-width="0.8"/>
      <rect x="482" y="50" width="28" height="100" fill="#C0392B"/><text x="496" y="46" font-weight="bold">33.2%</text><text x="496" y="162">North</text>
      <rect x="522" y="58" width="28" height="92" fill="#D97706"/><text x="536" y="54" font-weight="bold">30.6%</text><text x="536" y="162">East</text>
      <rect x="562" y="76" width="28" height="74" fill="#2563EB"/><text x="576" y="72" font-weight="bold">24.6%</text><text x="576" y="162">West</text>
      <rect x="602" y="114" width="28" height="36" fill="#0D9488"/><text x="616" y="110" font-weight="bold">12.1%</text><text x="616" y="162">Central</text>
      <rect x="642" y="114" width="28" height="36" fill="#0D9488"/><text x="656" y="110" font-weight="bold">11.9%</text><text x="656" y="162">South</text>
    </g>
    <text x="345" y="186" font-size="7.8" font-style="italic" fill="#475569" text-anchor="middle">Source: Aggregated from DV Data Set.csv (n = 163,271 accidents; 2023–2024; 50 Indian cities; 19 States/UTs)</text>
  </g>
</svg>
"""

def page_shell(inner, page_label=None, running_header=True):
    hdr = f"""
    <div class="running-hdr">{HEADER_TITLE}</div>
    """ if running_header else ""
    if page_label is None:
        ftr = ""
    elif page_label in ("i", "ii", "iii", "iv"):
        ftr = f"""<div class="running-ftr roman"><span>{page_label}</span></div>"""
    else:
        ftr = f"""<div class="running-ftr"><span>Dept. of CS&amp;E (Data Science), AIT, CKM</span><span>{page_label}</span></div>"""
    return f"""
    <section class="sheet">
      <div class="frame">
        {hdr}
        <div class="content">{inner}</div>
        {ftr}
      </div>
    </section>
    """

# Helper to build student table rows on cover page
student_rows_html = "\n".join(
    f"<tr><td>{html_mod.escape(n)}</td><td>{html_mod.escape(u)}</td></tr>"
    for n, u in STUDENTS
)
ack_students_html = "<br/>".join(
    f"<strong>{html_mod.escape(n)} ({html_mod.escape(u)})</strong>"
    for n, u in STUDENTS
)
cert_students_html = (
    "<strong>Girish K B (4AI24CD011)</strong>, "
    "<strong>Mohan Kumar H M (4AI24CD011)</strong>, "
    "<strong>Pavan Kumar K (4AI24CD011)</strong> and "
    "<strong>Vijaya P S (4AI24CD405)</strong>"
)

pages = []

# ===========================================================================
# PAGE 1: COVER PAGE (Exact AIT/VTU template)
# ===========================================================================
pages.append(page_shell(f"""
  <div class="cover">
    <div class="cover-top">
      <img src="{LOGO_VTU}" class="logo-vtu" alt="VTU Logo"/>
      <div class="cover-uni">
        <div class="uni-name">VISVESVARAYA TECHNOLOGICAL UNIVERSITY</div>
        <div class="uni-loc">&ldquo;Jnana Sangama&rdquo;, Belagavi &ndash; 590018, Karnataka</div>
      </div>
      <img src="{LOGO_AIT}" class="logo-ait" alt="AIT Logo"/>
    </div>

    <div class="cover-sub">A Mini Project Report on</div>
    <div class="cover-title">{REPORT_TITLE}</div>
    <div class="cover-course">Data Visualization Lab | Course Code: BAIL504 | Semester: V</div>
    <div class="cover-degree-lead">Submitted in partial fulfilment of the requirements for the award of the Degree of</div>
    <div class="cover-degree">BACHELOR OF ENGINEERING</div>
    <div class="cover-in">in</div>
    <div class="cover-branch">Computer Science and Engineering (Data Science)</div>

    <table class="cover-table">
      <thead>
        <tr><th style="width:62%;">Submitted by</th><th style="width:38%;">USN</th></tr>
      </thead>
      <tbody>
        {student_rows_html}
      </tbody>
    </table>

    <div class="cover-guide-lead">Under the guidance of</div>
    <div class="cover-guides">
      Prof. Shalini I S<br/>
      Prof. Gagana Deepa J<br/>
      Dr. Adarsh M J
    </div>

    <div class="cover-ds-wrap">
      <img src="{LOGO_DS}" class="logo-ds" alt="Data Science Dept Logo"/>
    </div>

    <div class="cover-dept">
      <div class="dept-line1">Department of Computer Science and Engineering (Data Science)</div>
      <div class="dept-line2">Adichunchanagiri Institute of Technology</div>
      <div class="dept-line3">Chikkamagaluru &ndash; 577102, Karnataka, India</div>
      <div class="dept-line4">Academic Year &ndash; 2026&ndash;27</div>
    </div>
  </div>
""", page_label=None, running_header=False))

# ===========================================================================
# PAGE 2: CERTIFICATE (Exact AIT/VTU template)
# ===========================================================================
pages.append(page_shell(f"""
  <div class="cert">
    <div class="cert-top">
      <img src="{LOGO_AIT}" class="logo-ait-sm" alt="AIT Logo"/>
      <div class="cert-college">
        <div class="c-name">Adichunchanagiri Institute of Technology</div>
        <div class="c-loc">Chikkamagaluru, Karnataka</div>
        <div class="c-dept">Department of Computer Science and Engineering (Data Science)</div>
        <div class="c-aff">(Affiliated to Visvesvaraya Technological University, Belagavi)</div>
      </div>
      <img src="{LOGO_DS}" class="logo-ds-sm" alt="DS Logo"/>
    </div>

    <h1 class="cert-heading">CERTIFICATE</h1>

    <p class="cert-body">
      This is to certify that the Mini Project work entitled
      <strong>&ldquo;India Road Accidents Monitoring and Analytics Dashboard using Power BI&rdquo;</strong>
      is a bonafide work carried out by {cert_students_html} in partial fulfilment of the requirements
      of the Data Visualization Lab (BAIL504) of the fifth Semester B.E. Programme in Computer Science
      and Engineering (Data Science) of Visvesvaraya Technological University, Belagavi, during the
      academic year 2026-27.
    </p>
    <p class="cert-body">
      It is certified that all corrections and suggestions indicated for internal assessment have been
      incorporated in the report. The mini project report has been approved as it satisfies the academic
      requirements in respect of the mini project work prescribed for the said Degree.
    </p>

    <div class="cert-sigs-row">
      <div class="sig-box">
        <div class="sig-name">Prof. Shalini I S <sub>B.E., M.Tech</sub></div>
        <div class="sig-role">Asst. Professor</div>
        <div class="sig-dept">Dept. of CS&amp;E (Data Science)</div>
      </div>
      <div class="sig-box">
        <div class="sig-name">Prof. Gagana Deepa J <sub>B.E., M.Tech.</sub></div>
        <div class="sig-role">Asst. Professor</div>
        <div class="sig-dept">Dept. of CS&amp;E (Data Science)</div>
      </div>
    </div>

    <div class="cert-hod">
      <div class="sig-name">Dr. Adarsh M J <sub>B.E., M.Tech., Ph.D</sub></div>
      <div class="sig-role">Head of Dept.</div>
      <div class="sig-dept">Dept. of CS&amp;E (Data Science)</div>
    </div>
  </div>
""", page_label=None, running_header=False))

# ===========================================================================
# PAGE i: ABSTRACT
# ===========================================================================
pages.append(page_shell("""
  <h1 class="fm-title">ABSTRACT</h1>
  <p>
    Road traffic accidents remain one of the most pressing public-safety challenges in India, claiming
    tens of thousands of lives every year across highways, urban arterials and local streets. Raw
    accident logs containing hundreds of thousands of records make it difficult for traffic planners,
    police departments and policymakers to quickly identify high-lethality cities, peak risk hours,
    vulnerable road users and primary collision causes. This mini project, <em>&ldquo;India Road Accidents
    Monitoring and Analytics Dashboard using Power BI&rdquo;</em>, was carried out as part of the Data
    Visualization Lab (BAIL504) to transform large-scale accident data into clear, actionable visual
    intelligence.
  </p>
  <p>
    The project uses a comprehensive dataset (<code>DV Data Set.csv</code>) comprising <strong>163,271
    road accident records</strong> spanning two full calendar years (1 January 2023 to 31 December 2024)
    across <strong>50 Indian cities</strong> and 14 core attributes, with zero missing values and zero
    duplicate identifiers. Using Microsoft Power BI Desktop stored as a modern Power BI Project
    (<code>.pbip</code> with TMDL semantic model and PBIR report format), the data was cleaned in Power
    Query (M), enriched with engineered columns (<code>Accident Outcome</code>, <code>Fatality Group</code>,
    <code>Casualty Group</code>, weighted <code>Risk Score</code>, Indian <code>Season</code> and
    <code>DayNight</code>), and organised into a star schema featuring <code>Fact_Accidents</code> and
    three dimension tables: <code>Dim_City</code> (mapped to 19 States/UTs, 5 regions, safety tiers and
    exact latitude/longitude coordinates), <code>Dim_Date</code> and <code>Dim_Hour</code>. A dedicated
    <code>_Measures</code> table holds <strong>35 DAX measures</strong> driving KPI cards, combo charts,
    an interactive India bubble map, a 50-city scorecard, an auto-updating executive insight banner and
    an AI Decomposition Tree across six report pages (75 visuals).
  </p>
  <p>
    Analysis of the dataset reveals <strong>34,441 fatalities</strong> and <strong>148,532 injuries</strong>
    (182,973 total casualties) with an overall fatal accident rate of <strong>18.9%</strong> (30,875 fatal
    accidents). While South India accounts for the highest volume (68,519 accidents; 42.0%), North India
    exhibits nearly triple the lethality (33.2% fatal rate vs. 11.9%) and more total deaths (11,445 vs.
    9,039). Ludhiana (70.4%), Amritsar (64.3%), Asansol Durgapur (60.7%) and Jamshedpur (60.7%) record
    over ten times the fatality rate of Kochi (5.3%). Over-speeding accounts for 68.6% of all accidents,
    Two-Wheelers and Pedestrians represent 77.1% of victims, and the evening rush window (17:00&ndash;19:00)
    peaks at 18:00 with 12,525 incidents. The project strengthened practical skills in data cleaning,
    dimensional modelling, DAX analytics, geospatial mapping, visual design and technical documentation.
  </p>
""", page_label="i", running_header=False))

# ===========================================================================
# PAGE ii: ACKNOWLEDGEMENTS
# ===========================================================================
pages.append(page_shell(f"""
  <h1 class="fm-title">ACKNOWLEDGEMENTS</h1>
  <p>
    We express our humble Pranamas to his divine soul <strong>Parama Poojya Jagadguru Padma Bhushana
    Sri Sri Sri Dr. Balagangadharanatha Maha Swamiji</strong> and Pranamas to <strong>Parama Poojya
    Jagadguru Sri Sri Sri Dr. Nirmalanandanatha Maha Swamiji</strong> and also to <strong>Sri Sri
    Gunanatha Swamiji</strong> Sringeri Branch Chikkamagaluru, who have showered their blessings on us.
  </p>
  <p>
    We express our sincere gratitude to <strong>Dr. Goutham M A</strong>, Principal, Adichunchanagiri
    Institute of Technology, for providing the infrastructure and the academic environment needed to
    carry out this mini project.
  </p>
  <p>
    We thank <strong>Dr. Adarsh M J</strong>, Associate Professor and Head, Department of Computer
    Science and Engineering (Data Science), for the constant encouragement and support to complete this
    mini project.
  </p>
  <p>
    We are deeply indebted to <strong>Prof. Shalini I S</strong> and <strong>Prof. Gagana Deepa J</strong>,
    for the valuable technical guidance and timely feedback for carrying out this mini project.
  </p>
  <p>
    We also thank the faculty members who evaluated our work, and our parents and friends for their
    unwavering support.
  </p>
  <div class="ack-names">
    {ack_students_html}
  </div>
""", page_label="ii", running_header=False))

# ===========================================================================
# PAGE iii: CONTENTS (Exact page numbers!)
# ===========================================================================
toc_entries = [
    ("CHAPTER 1: INTRODUCTION", "1", True),
    ("1.1 Background", "1", False),
    ("1.2 Overview of Data Visualization and Power BI", "1", False),
    ("1.3 Problem Statement", "2", False),
    ("1.4 Objectives", "2", False),
    ("1.5 Scope and Limitations", "2", False),
    ("1.6 Mapping to Course Outcomes", "3", False),
    ("1.7 Organisation of the Report", "3", False),
    ("CHAPTER 2: SYSTEM DESIGN", "4", True),
    ("2.1 Methodology", "4", False),
    ("2.2 Requirement Analysis", "4", False),
    ("2.3 Dataset Description", "5", False),
    ("2.4 System Architecture", "6", False),
    ("2.5 Data Model", "7", False),
    ("2.6 Dashboard Layout Design", "7", False),
    ("CHAPTER 3: IMPLEMENTATION", "8", True),
    ("3.1 Connecting to the Data Source", "8", False),
    ("3.2 Data Cleaning and Transformation", "8", False),
    ("3.3 Data Modelling and DAX Measures", "9", False),
    ("3.4 Creating the Visualizations", "10", False),
    ("3.5 Filters, Slicers and Interactions", "11", False),
    ("3.6 Formatting, Theme and Publishing", "11", False),
    ("CHAPTER 4: RESULTS AND DISCUSSION", "12", True),
    ("4.1 Dashboard Output", "12", False),
    ("4.2 Key Insights", "15", False),
    ("4.3 Testing and Validation", "16", False),
    ("4.4 Discussion", "17", False),
    ("4.5 Limitations", "17", False),
    ("4.6 Course Outcome Attainment (Self-Assessment)", "17", False),
    ("CHAPTER 5: CONCLUSION AND FUTURE SCOPE", "18", True),
    ("5.1 Conclusion", "18", False),
    ("5.2 Future Scope", "18", False),
    ("REFERENCES", "19", True),
    ("SUSTAINABLE DEVELOPMENT GOALS", "20", True),
]
toc_rows = "\n".join(
    f'<div class="toc-row {"toc-ch" if is_ch else "toc-sec"}"><span class="toc-lbl">{t}</span><span class="toc-dots"></span><span class="toc-pg">{p}</span></div>'
    for t, p, is_ch in toc_entries
)
pages.append(page_shell(f"""
  <h1 class="fm-title">CONTENTS</h1>
  <div class="toc-wrap">{toc_rows}</div>
""", page_label="iii", running_header=False))

# ===========================================================================
# PAGE iv: LIST OF FIGURES & LIST OF TABLES
# ===========================================================================
lof = [
    ("2.1", "Development methodology followed in the project", "4"),
    ("2.2", "System architecture of the Power BI solution", "6"),
    ("2.3", "Data model (star schema with Dim_City, Dim_Date and Dim_Hour)", "7"),
    ("2.4", "Dashboard layout (wireframe of the Executive Overview page)", "7"),
    ("4.1", "Final dashboard &ndash; Executive Overview page", "12"),
    ("4.2", "Geographic Intelligence &ndash; India Map, Regions &amp; States page", "12"),
    ("4.3", "City Safety Scorecard &ndash; Volume vs Lethality Matrix page", "13"),
    ("4.4", "Temporal, Seasonal &amp; Day/Night Patterns page", "13"),
    ("4.5", "Risk Factors, Causes &amp; Vulnerable Road Users page", "14"),
    ("4.6", "Interactive AI Explorer &ndash; Decomposition Tree &amp; Auto-Insights page", "14"),
    ("4.7", "Insights summary &ndash; (a) road user share, (b) top lethal states, (c) regional fatality rate", "15"),
]
lot = [
    ("1.1", "Mapping of work to Course Outcomes", "3"),
    ("2.1", "Functional requirements", "4"),
    ("2.2", "Hardware and software requirements", "5"),
    ("2.3", "Dataset attributes (DV Data Set.csv and engineered columns)", "6"),
    ("3.1", "Data preparation steps in Power Query (M)", "8"),
    ("3.2", "DAX measures created (selection from 35 measures)", "9"),
    ("3.3", "Visuals used across the six dashboard pages", "10"),
    ("4.1", "Dashboard test cases and results", "16"),
    ("4.2", "Challenges faced and solutions", "17"),
    ("4.3", "Course Outcome attainment (self-assessment)", "17"),
    ("A.1", "Mapping of the project to Sustainable Development Goals", "20"),
]
lof_rows = "\n".join(f"<tr><td class='tc'>{n}</td><td>{t}</td><td class='tc'>{p}</td></tr>" for n,t,p in lof)
lot_rows = "\n".join(f"<tr><td class='tc'>{n}</td><td>{t}</td><td class='tc'>{p}</td></tr>" for n,t,p in lot)

pages.append(page_shell(f"""
  <h1 class="fm-title" style="margin-bottom:8px;">LIST OF FIGURES</h1>
  <table class="data-tbl compact">
    <thead><tr><th style="width:14%;">Figure No.</th><th>Title</th><th style="width:10%;">Page</th></tr></thead>
    <tbody>{lof_rows}</tbody>
  </table>
  <h1 class="fm-title" style="margin:18px 0 8px;">LIST OF TABLES</h1>
  <table class="data-tbl compact">
    <thead><tr><th style="width:14%;">Table No.</th><th>Title</th><th style="width:10%;">Page</th></tr></thead>
    <tbody>{lot_rows}</tbody>
  </table>
""", page_label="iv", running_header=False))

# ===========================================================================
# PAGE 1: CHAPTER 1 INTRODUCTION (1.1, 1.2)
# ===========================================================================
pages.append(page_shell("""
  <h1 class="ch-title">CHAPTER 1: INTRODUCTION</h1>
  <h2>1.1 Background</h2>
  <p>
    Road transport forms the backbone of mobility and commerce in India, connecting metropolitan
    centres, industrial corridors and rural settlements. Alongside rapid motorisation and urban growth,
    road traffic crashes have become a critical public-health and economic concern. Governments, traffic
    police and urban safety authorities accumulate massive volumes of incident logs capturing date,
    time, city, road classification, junction layout, weather condition, congestion level, primary cause,
    victim category and casualty counts.
  </p>
  <p>
    However, raw comma-separated files containing over one lakh rows conceal vital patterns that
    decision makers need to act upon quickly. Reading spreadsheet rows cannot immediately reveal
    whether a high-volume city is also the most lethal, which hour of the day sees the sharpest surge in
    fatal collisions, or which category of road user bears disproportionate risk. Data visualization
    bridges this gap by converting dense tabular records into intuitive charts, maps and KPI indicators
    where trends, outliers and correlations emerge within seconds.
  </p>
  <p>
    This mini project presents an interactive, multi-page analytics solution built in <strong>Microsoft
    Power BI</strong> using 163,271 verified road accident records across 50 Indian cities during
    2023&ndash;2024. The dashboard equips analysts and administrators to inspect national trends,
    compare city lethality against volume, evaluate regional disparities and dynamically investigate
    root causes of fatalities through an AI-powered Decomposition Tree.
  </p>

  <h2>1.2 Overview of Data Visualization and Power BI</h2>
  <p>
    Visual perception research established by Stephen Few [3] and Cole Nussbaumer Knaflic [4] shows
    that human vision processes position, bar length, spatial clustering and purposeful colour far faster
    than rows of digits. Effective dashboard design therefore relies on clean chart selection, a
    restrained colour palette, descriptive titles, clear hierarchy and elimination of non-data clutter.
  </p>
  <p>
    Microsoft Power BI [1], [2] is an industry-standard business intelligence platform comprising
    <strong>Power BI Desktop</strong> (for data connection, modelling and visual authoring),
    <strong>Power BI Service</strong> (for cloud publishing and collaboration) and <strong>Power BI
    Mobile</strong>. Its workflow follows five structured stages: connect to raw data, clean and shape
    it via Power Query (M), build a dimensional star schema with DAX (Data Analysis Expressions) [5]
    measures, design interactive report visuals, and publish or share the resulting workbook.
  </p>
  <p>
    This project stores its source files using the modern <strong>Power BI Project (<code>.pbip</code>)</strong>
    developer format [9], separating the semantic model (<strong>TMDL</strong> text definitions) from the
    report layout (<strong>PBIR</strong> JSON definitions). Data is loaded in <strong>Import mode</strong>
    into the high-speed in-memory VertiPaq engine, ensuring sub-second slicing and cross-filtering across
    all 163,271 accident records without requiring an external database server.
  </p>
""", page_label="1"))

# ===========================================================================
# PAGE 2: 1.3 Problem Statement, 1.4 Objectives, 1.5 Scope & Limitations
# ===========================================================================
pages.append(page_shell("""
  <h2>1.3 Problem Statement</h2>
  <p>
    To design and develop an interactive, multi-page Microsoft Power BI dashboard that transforms
    163,271 raw Indian road accident records (2023&ndash;2024) into an actionable analytical view,
    enabling stakeholders to identify high-lethality cities, regional disparities, peak risk hours,
    dominant causes and vulnerable road users that remain hidden in flat tabular files.
  </p>

  <h2>1.4 Objectives</h2>
  <ol>
    <li>To understand and apply core data visualization and perceptual design principles for clear,
        at-a-glance decision support in public road safety.</li>
    <li>To audit, clean and enrich the raw 163,271-row CSV dataset using Power Query (M) parameters,
        data-type enforcement, whitespace trimming and engineered risk classifications.</li>
    <li>To design a normalised star-schema semantic model combining <code>Fact_Accidents</code> with
        geographic (<code>Dim_City</code>), calendar (<code>Dim_Date</code>) and hourly
        (<code>Dim_Hour</code>) dimension tables, supported by 35 reusable DAX measures.</li>
    <li>To construct an interactive six-page Power BI dashboard featuring KPI cards, line and combo
        charts, an India bubble map, a 50-city safety scorecard, heat-matrix tables, cross-filtering
        slicers, a dynamic narrative insight card and an AI Decomposition Tree.</li>
    <li>To validate dashboard accuracy against the source dataset, interpret key findings objectively,
        and document the complete engineering process professionally.</li>
  </ol>

  <h2>1.5 Scope and Limitations</h2>
  <p><strong>Scope:</strong></p>
  <ul>
    <li>Analysis of <strong>163,271 road accident records</strong> covering two complete years
        (1 January 2023 to 31 December 2024) across <strong>50 Indian cities</strong>, 19 States/UTs
        and 5 geographic regions (North, South, West, Central and East).</li>
    <li>A parameterised Power BI Project (<code>road accident.pbip</code> / <code>.pbix</code>) with
        5 semantic model tables, 35 DAX measures, 6 report pages and 75 interactive visuals.</li>
    <li>Geospatial mapping using exact city latitude and longitude coordinates, temporal profiling by
        hour, weekday, month, year and Indian season, and root-cause drill-down analytics.</li>
  </ul>
  <p><strong>Out of scope:</strong> Live GPS/CCTV police feeds, vehicle registration or driver demographic
     profiles, hospital trauma-response timestamps and predictive machine-learning crash forecasting.</p>
  <p><strong>Limitations:</strong></p>
  <ul>
    <li>The source CSV is a static snapshot (2023&ndash;2024) and does not stream real-time incidents.</li>
    <li>Exact street-level coordinates, alcohol blood-level readings and helmet/seatbelt compliance flags
        are not present in the dataset; geographic mapping is therefore aggregated at city level.</li>
    <li>The <code>Others</code> category represents 22.7% of causes (37,060 accidents), limiting
        granularity for minor contributing factors.</li>
    <li>No population or vehicle-count denominators are supplied, so city comparisons use total volume
        and case fatality rate (%) rather than accidents per 100,000 inhabitants.</li>
  </ul>
""", page_label="2"))

# ===========================================================================
# PAGE 3: 1.6 Mapping to Course Outcomes, 1.7 Organisation of Report
# ===========================================================================
pages.append(page_shell("""
  <h2>1.6 Mapping to Course Outcomes</h2>
  <p>
    The course outcomes for the Data Visualization Lab (BAIL504) are mapped from the Visvesvaraya
    Technological University (VTU) syllabus [10] to the deliverables of this project in Table 1.1.
  </p>
  <div class="tbl-cap">Table 1.1: Mapping of work to Course Outcomes</div>
  <table class="data-tbl">
    <thead>
      <tr>
        <th style="width:27%;">Course Outcome</th>
        <th>How it is addressed in this project</th>
        <th style="width:14%;">Section</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>CO1:</strong> Design experiments to create basic charts and graphs using Tableau and Power BI</td>
        <td>KPI cards, line charts, donut charts, clustered &amp; 100% stacked bar charts, stacked column chart, combo charts, scatter bubble matrix, India map, matrix tables and AI Decomposition Tree built in Power BI</td>
        <td class="tc">3.4</td>
      </tr>
      <tr>
        <td><strong>CO2:</strong> Develop the solution for a real-world problem</td>
        <td>End-to-end Indian road safety analytics platform built from 163,271 records with Power Query ETL, star-schema modelling, 35 DAX measures and six interactive dashboard pages</td>
        <td class="tc">Chapters 2, 3</td>
      </tr>
      <tr>
        <td><strong>CO3:</strong> Analyze results and produce written documentation</td>
        <td>Quantitative insights, source-data reconciliation tests, challenge analysis, SDG mapping and this structured mini project report</td>
        <td class="tc">Chapter 4</td>
      </tr>
    </tbody>
  </table>

  <h2>1.7 Organisation of the Report</h2>
  <p>
    This report is structured into five chapters followed by references and Sustainable Development Goals
    (SDG) alignment:
  </p>
  <ul>
    <li><strong>Chapter 1 &ndash; Introduction:</strong> Establishes the road-safety background,
        reviews data visualization and Power BI fundamentals, defines the problem statement, objectives,
        scope, limitations and Course Outcome mapping.</li>
    <li><strong>Chapter 2 &ndash; System Design:</strong> Presents the iterative six-phase methodology,
        functional, non-functional, hardware and software requirements, complete dataset description,
        system architecture, star-schema data model and dashboard layout wireframe.</li>
    <li><strong>Chapter 3 &ndash; Implementation:</strong> Details parameterised CSV ingestion, Power Query
        cleaning steps, TMDL model enrichment, DAX measures with sample code, page-by-page visual
        configuration, slicer interactions and custom theme formatting.</li>
    <li><strong>Chapter 4 &ndash; Results and Discussion:</strong> Displays screenshots of all six
        finished Power BI dashboard pages, synthesises quantitative insights, presents ten validation
        test cases, discusses challenges and solutions, notes limitations and assesses CO attainment.</li>
    <li><strong>Chapter 5 &ndash; Conclusion and Future Scope:</strong> Summarises project outcomes and
        outlines practical extensions such as ML fatality prediction, live police feeds and row-level
        security.</li>
  </ul>
""", page_label="3"))

# ===========================================================================
# PAGE 4: CHAPTER 2 SYSTEM DESIGN (2.1 Methodology, 2.2.1 Functional Reqs)
# ===========================================================================
pages.append(page_shell(f"""
  <h1 class="ch-title">CHAPTER 2: SYSTEM DESIGN</h1>
  <h2>2.1 Methodology</h2>
  <p>
    An iterative six-phase development methodology was adopted so that the data model, visual hierarchy,
    colour encoding and analytical depth could be refined continuously after each review. The phases
    progressed from requirement analysis and raw dataset profiling, through Power Query ETL and
    star-schema design, to DAX formulation, six-page report construction, testing and documentation.
    Figure 2.1 illustrates the complete workflow.
  </p>
  {SVG_METHODOLOGY}
  <div class="fig-cap">Figure 2.1: Development methodology followed in the project</div>

  <h2>2.2 Requirement Analysis</h2>
  <h3>2.2.1 Functional Requirements</h3>
  <p>Table 2.1 summarises the key functional requirements defined for the dashboard solution.</p>
  <div class="tbl-cap">Table 2.1: Functional requirements</div>
  <table class="data-tbl">
    <thead>
      <tr><th style="width:10%;">ID</th><th>Requirement</th><th style="width:14%;">Priority</th></tr>
    </thead>
    <tbody>
      <tr><td class="tc">FR1</td><td>The system shall ingest all 163,271 accident records from <code>DV Data Set.csv</code> via a configurable Power Query parameter (<code>DataFilePath</code>).</td><td class="tc">High</td></tr>
      <tr><td class="tc">FR2</td><td>The semantic model shall enrich cities with State, Region, City Tier, Safety Tier and latitude/longitude coordinates without altering source rows.</td><td class="tc">High</td></tr>
      <tr><td class="tc">FR3</td><td>The dashboard shall display headline KPIs: Total Accidents, Fatal Accidents, Total Killed, Total Injured, Fatality Rate %, Multi-Fatal Events and Mass Casualty Events.</td><td class="tc">High</td></tr>
      <tr><td class="tc">FR4</td><td>The system shall visualize monthly and YoY trends (2023 vs. 2024), hourly severity distributions, weekday patterns and Indian seasonal breakdowns.</td><td class="tc">High</td></tr>
      <tr><td class="tc">FR5</td><td>The dashboard shall render an interactive India bubble map sized by deaths and coloured by City Safety Tier alongside a State/UT lethality ranking.</td><td class="tc">High</td></tr>
      <tr><td class="tc">FR6</td><td>The user shall interactively filter all visuals using dropdown slicers for Year, Region, State, Safety Tier, Severity, Road Type, Cause, Junction Type and Traffic Congestion.</td><td class="tc">High</td></tr>
      <tr><td class="tc">FR7</td><td>The report shall provide a sortable 50-city Safety Scorecard benchmarking each city&rsquo;s fatality rate against the national average (1.00x index).</td><td class="tc">Medium</td></tr>
      <tr><td class="tc">FR8</td><td>The report shall offer an AI Decomposition Tree and an auto-generated Executive Insight measure that updates dynamically with every slicer selection.</td><td class="tc">Medium</td></tr>
    </tbody>
  </table>
""", page_label="4"))

# ===========================================================================
# PAGE 5: 2.2.2 NFR, 2.2.3 HW/SW, 2.3 Dataset Description
# ===========================================================================
pages.append(page_shell("""
  <h3>2.2.2 Non-Functional Requirements</h3>
  <ul>
    <li><strong>Performance:</strong> Import-mode VertiPaq storage keeps all slicer changes, map zooms and
        cross-highlighting operations under one second across 163,271 rows.</li>
    <li><strong>Data Integrity:</strong> Zero duplicate <code>Accident ID</code> values, zero null entries,
        exact alignment between <code>Hour</code> and <code>Time</code>, and strict avoidance of circular
        DAX dependencies.</li>
    <li><strong>Visual Clarity:</strong> Semantic colour coding reserves Crimson Red (<code>#C0392B</code>)
        strictly for Fatal incidents, Amber (<code>#D97706</code>) for Injury, Slate Gray
        (<code>#64748B</code>) for No Injury and Navy (<code>#0F2942</code>) for structural hierarchy.</li>
    <li><strong>Usability:</strong> Consistent top header banners, uniform slicer positioning, disabled
        duplicate KPI labels and clear page tabs allow first-time viewers to navigate effortlessly.</li>
    <li><strong>Maintainability:</strong> Storing the solution as a Power BI Project (<code>.pbip</code>)
        using plain-text TMDL and PBIR files enables transparent inspection, repeatable builds and
        version control.</li>
    <li><strong>Portability:</strong> Parameterising <code>DataFilePath</code> lets the CSV file be moved
        to any directory without rewriting Power Query transformations, and exporting to <code>.pbix</code>
        creates a single self-contained file.</li>
  </ul>

  <h3>2.2.3 Hardware and Software Requirements</h3>
  <div class="tbl-cap">Table 2.2: Hardware and software requirements</div>
  <table class="data-tbl">
    <thead><tr><th style="width:28%;">Item</th><th>Specification</th></tr></thead>
    <tbody>
      <tr><td>Processor</td><td>Intel Core i5 (8th Gen) or higher / AMD Ryzen 5 equivalent</td></tr>
      <tr><td>RAM</td><td>8 GB minimum (16 GB recommended for smooth Power BI authoring)</td></tr>
      <tr><td>Operating System</td><td>Windows 10 / Windows 11 (64-bit)</td></tr>
      <tr><td>BI Platform</td><td>Microsoft Power BI Desktop v2.160.1233.0 (PBIP / TMDL / PBIR support)</td></tr>
      <tr><td>Query &amp; Modelling</td><td>Power Query (M language) &amp; DAX (Data Analysis Expressions)</td></tr>
      <tr><td>Data Profiling / Validation</td><td>Python 3.14 (standard <code>csv</code>, <code>collections</code>, <code>json</code> validation scripts)</td></tr>
      <tr><td>Source Dataset</td><td><code>DV Data Set.csv</code> (163,271 rows, 14 columns, UTF-8 encoded)</td></tr>
      <tr><td>Theme &amp; Delivery</td><td>Custom JSON theme (<code>RoadSafetyTheme_v2.json</code>); <code>.pbip</code> &amp; <code>.pbix</code></td></tr>
    </tbody>
  </table>

  <h2>2.3 Dataset Description</h2>
  <p>
    The project uses <code>DV Data Set.csv</code>, a comprehensive urban road accident dataset covering
    two consecutive calendar years from <strong>1 January 2023 to 31 December 2024</strong> (731 unique
    days, including the 2024 leap year). The dataset contains <strong>163,271 unique accident records</strong>
    (81,144 in 2023 and 82,127 in 2024) spanning <strong>50 Indian cities</strong> across 19 States/UTs.
    Automated profiling confirmed <strong>0 null values</strong>, <strong>0 duplicate Accident IDs</strong>
    and <strong>0 mismatches</strong> between the <code>Time</code> timestamp and the integer
    <code>Hour</code> column.
  </p>
  <p>
    During semantic modelling, the 14 raw source attributes were augmented with derived risk
    classifications and a geographic dimension table. Table 2.3 documents every source and engineered
    attribute used across the dashboard.
  </p>
""", page_label="5"))

# ===========================================================================
# PAGE 6: Table 2.3 + 2.4 System Architecture + Fig 2.2
# ===========================================================================
pages.append(page_shell(f"""
  <div class="tbl-cap" style="margin-top:0;">Table 2.3: Dataset attributes (<code>DV Data Set.csv</code> and engineered columns)</div>
  <table class="data-tbl compact">
    <thead><tr><th style="width:24%;">Attribute</th><th style="width:16%;">Data Type</th><th>Description / Domain</th></tr></thead>
    <tbody>
      <tr><td><code>Accident ID</code></td><td>Text</td><td>Unique identifier (<code>ACC000001</code> &ndash; <code>ACC163271</code>)</td></tr>
      <tr><td><code>Date</code>, <code>Time</code>, <code>Hour</code></td><td>Date, Text, Int64</td><td>Incident date (2023&ndash;2024), HH:MM timestamp and hour (0&ndash;23)</td></tr>
      <tr><td><code>City</code></td><td>Text (City)</td><td>50 Indian cities (Delhi, Bengaluru, Mumbai, Ludhiana, Kochi, etc.)</td></tr>
      <tr><td><code>Road Type</code></td><td>Text</td><td>4 types: National Highway, Urban Arterial, Local Road, State Highway</td></tr>
      <tr><td><code>Junction Type</code></td><td>Text</td><td>5 layouts: Straight Road, Four-arm, T-Junction, Roundabout, Y-Junction</td></tr>
      <tr><td><code>Weather</code></td><td>Text</td><td>4 conditions: Clear, Cloudy, Rain, Fog</td></tr>
      <tr><td><code>Traffic Congestion</code></td><td>Text</td><td>3 levels: Low, Medium, High</td></tr>
      <tr><td><code>Cause</code></td><td>Text</td><td>6 causes: Over-speeding, Others, Wrong Side, Drunk Driving, Mobile Phone, Jumping Red Light</td></tr>
      <tr><td><code>Road User</code></td><td>Text</td><td>9 groups: Two-Wheelers, Pedestrians, Cars/LMVs, Auto Rickshaws, Bicycles, Trucks/lorries, Buses, Other NMT, Others</td></tr>
      <tr><td><code>Severity</code></td><td>Text</td><td>3 classes: Fatal (30,875), Injury (67,338), No Injury (65,058)</td></tr>
      <tr><td><code>Killed</code>, <code>Injured</code></td><td>Int64</td><td>Persons killed (0&ndash;3) and injured (0&ndash;12) per incident</td></tr>
      <tr><td><code>Severity Order</code> <em>(M)</em></td><td>Int64 (Hidden)</td><td>Physical sort key built in Power Query (Fatal=1, Injury=2, No Injury=3)</td></tr>
      <tr><td><code>Casualties</code> <em>(DAX)</em></td><td>Int64</td><td>Calculated total: <code>Killed + Injured</code></td></tr>
      <tr><td><code>Accident Outcome</code> <em>(DAX)</em></td><td>Text</td><td>Fatal + Injury, Fatal Only, Injury Only or No Injury</td></tr>
      <tr><td><code>Fatality Group</code> <em>(DAX)</em></td><td>Text</td><td>Multi-Fatal (2+), Single Fatal (1) or Non-Fatal (0)</td></tr>
      <tr><td><code>Casualty Group</code> <em>(DAX)</em></td><td>Text</td><td>None (0), Single (1), Multiple (2&ndash;4) or Mass Casualty (5+)</td></tr>
      <tr><td><code>Risk Score</code> <em>(DAX)</em></td><td>Int64</td><td>Weighted severity metric: <code>10 &times; Killed + 2 &times; Injured</code></td></tr>
    </tbody>
  </table>

  <h2>2.4 System Architecture</h2>
  <p>
    The architecture follows a self-contained four-layer local BI pipeline designed for portability,
    transparency and rapid interactivity (Figure 2.2). Raw incident records reside in
    <code>DV Data Set.csv</code> and are ingested through Power Query (M) using the parameter
    <code>DataFilePath</code>. Cleaning steps enforce types, trim text and compute the physical sort
    column <code>Severity Order</code> before loading data into the in-memory VertiPaq semantic model
    (TMDL). Enriched calculated dimension tables and 35 DAX measures sit inside the model layer,
    feeding the six-page PBIR report styled via <code>RoadSafetyTheme_v2.json</code>.
  </p>
  {SVG_ARCH}
  <div class="fig-cap">Figure 2.2: System architecture of the Power BI solution</div>
""", page_label="6"))

# ===========================================================================
# PAGE 7: 2.5 Data Model (Star Schema) + 2.6 Dashboard Layout Design
# ===========================================================================
pages.append(page_shell(f"""
  <h2>2.5 Data Model</h2>
  <p>
    A clean star schema was implemented inside the semantic model to separate quantitative fact records
    from descriptive analytical dimensions (Figure 2.3). The central fact table, <code>Fact_Accidents</code>,
    stores 163,271 rows with three single-direction many-to-one (<code>*:1</code>) relationships linking
    to: (i) <code>Dim_City</code> (50 Indian cities mapped to 19 States/UTs, 5 regions, City Tier, Safety
    Tier and latitude/longitude), (ii) <code>Dim_Date</code> (731 continuous calendar days with Indian
    seasons and weekday/weekend classification), and (iii) <code>Dim_Hour</code> (24 hourly buckets with
    time bands and day/night flags). All 35 DAX measures are grouped cleanly inside a dedicated
    <code>_Measures</code> container table across six display folders.
  </p>
  {SVG_STAR}
  <div class="fig-cap">Figure 2.3: Data model (star schema with Dim_City, Dim_Date and Dim_Hour)</div>

  <h2>2.6 Dashboard Layout Design</h2>
  <p>
    Every report page uses a standardised widescreen canvas (<strong>1280 &times; 720 px</strong>) with
    a soft slate-grey background (<code>#F1F5F9</code>) and white elevated cards featuring subtle drop
    shadows and rounded corners (8 px radius). A deep navy header strip (<code>#0F2942</code>) anchors
    the page title and subtitle, followed immediately by four uniform dropdown slicers (60 px height)
    and a high-contrast KPI card row (74 px height) with duplicate bottom category labels disabled.
    Primary trend charts occupy the largest upper-left area, comparison bars and scorecards sit below,
    and semantic colours are applied consistently across all six pages. Figure 2.4 presents the
    wireframe of the Executive Overview page.
  </p>
  {SVG_WIREFRAME}
  <div class="fig-cap">Figure 2.4: Dashboard layout (wireframe of the Executive Overview page)</div>
""", page_label="7"))

# ===========================================================================
# PAGE 8: CHAPTER 3 IMPLEMENTATION (3.1, 3.2 + M snippet)
# ===========================================================================
pages.append(page_shell("""
  <div class="tight">
  <h1 class="ch-title" style="margin-bottom:8px;">CHAPTER 3: IMPLEMENTATION</h1>
  <h2>3.1 Connecting to the Data Source</h2>
  <p>
    The project was configured as a Power BI Project (<code>.pbip</code>) connecting to
    <code>DV Data Set.csv</code> in Import mode. Rather than hard-coding the file location inside the
    table query, a required Power Query text parameter named <code>DataFilePath</code> was declared in
    <code>expressions.tmdl</code> pointing to <code>C:\\Users\\GIRISH K B\\Downloads\\DV Data Set.csv</code>.
    This design allows any evaluator to redirect the report to a local copy of the CSV via
    <em>Home &rarr; Transform data &rarr; Edit parameters</em> without modifying M transformation code.
    After saving the project, a complete Import refresh loads all 163,271 rows into VertiPaq memory.
  </p>

  <h2>3.2 Data Cleaning and Transformation</h2>
  <p>
    Data quality checks and structural transformations were executed deterministically inside Power
    Query (M) and verified using Python profiling scripts. Notably, computing <code>Severity Order</code>
    inside Power Query rather than DAX prevented the circular dependency error triggered when a sorted
    column (<code>Severity</code>) references a calculated sort column derived from itself. Table 3.1
    summarises the complete ETL pipeline.
  </p>
  <div class="tbl-cap">Table 3.1: Data preparation steps in Power Query (M)</div>
  <table class="data-tbl">
    <thead><tr><th style="width:8%;">Step</th><th style="width:36%;">Operation</th><th>Purpose</th></tr></thead>
    <tbody>
      <tr><td class="tc">1</td><td><code>Csv.Document(File.Contents(DataFilePath))</code></td><td>Read UTF-8 comma-delimited source file with 14 columns and proper CSV quote handling for fields like <em>&ldquo;Cars, Taxis, Vans &amp; LMVs&rdquo;</em></td></tr>
      <tr><td class="tc">2</td><td><code>Table.PromoteHeaders(..., [PromoteAllScalars=true])</code></td><td>Promote first row into clean, named schema headers</td></tr>
      <tr><td class="tc">3</td><td><code>Table.TransformColumnTypes(..., "en-US")</code></td><td>Enforce exact types: Date, Int64 (<code>Hour</code>, <code>Killed</code>, <code>Injured</code>) and Text across all categorical fields</td></tr>
      <tr><td class="tc">4</td><td><code>Table.TransformColumns(..., Text.Trim)</code></td><td>Remove stray leading/trailing whitespace across 8 categorical text columns to prevent split chart categories</td></tr>
      <tr><td class="tc">5</td><td><code>Table.AddColumn(..., "Severity Order")</code></td><td>Materialise integer sort key (Fatal=1, Injury=2, No Injury=3) as a physical source column to eliminate circular DAX sort dependency</td></tr>
      <tr><td class="tc">6</td><td>Automated Python Quality Audit</td><td>Verify 0 nulls, 0 duplicate <code>Accident ID</code> values, 0 <code>Hour</code>/<code>Time</code> mismatches and exact city-name matching against <code>Dim_City</code></td></tr>
    </tbody>
  </table>

  <p style="margin-top:8px;"><strong>Sample Power Query (M) script from <code>Fact_Accidents.tmdl</code>:</strong></p>
  <pre class="code-box">let
    Source = Csv.Document(File.Contents(DataFilePath),
                 [Delimiter=",", Columns=14, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes    = Table.TransformColumnTypes(PromotedHeaders, {
                          {"Accident ID", type text}, {"Date", type date}, {"Hour", Int64.Type},
                          {"Killed", Int64.Type}, {"Injured", Int64.Type}}, "en-US"),
    TrimmedText     = Table.TransformColumns(ChangedTypes, {{"City", Text.Trim, type text},
                          {"Road Type", Text.Trim, type text}, {"Severity", Text.Trim, type text}}),
    AddSeverityOrder = Table.AddColumn(TrimmedText, "Severity Order",
                          each if [Severity]="Fatal" then 1 else if [Severity]="Injury" then 2
                               else if [Severity]="No Injury" then 3 else 4, Int64.Type)
in
    AddSeverityOrder</pre>
  </div>
""", page_label="8"))

# ===========================================================================
# PAGE 9: 3.3 Data Modelling and DAX Measures
# ===========================================================================
pages.append(page_shell("""
  <div class="tight p9-fit">
  <h2 style="margin-top:2px;">3.3 Data Modelling and DAX Measures</h2>
  <p>
    Beyond the core source columns, three calculated dimension tables were added to support geographic,
    seasonal and intraday analysis: <code>Dim_City</code> (created using <code>DATATABLE</code> with
    exact coordinates, State, Region, City Tier and Safety Tier for all 50 cities), <code>Dim_Date</code>
    (generated via <code>CALENDAR(DATE(2023,1,1), DATE(2024,12,31))</code> with Indian seasons and
    chronological sort columns), and <code>Dim_Hour</code> (generated via <code>GENERATESERIES(0,23,1)</code>
    with time bands and daytime/nighttime classification). Appropriate data categories
    (<code>City</code>, <code>StateOrProvince</code>, <code>Country</code>, <code>Latitude</code>,
    <code>Longitude</code>) were assigned for accurate geocoding in Power BI maps.
  </p>
  <p>
    A dedicated <code>_Measures</code> table organises <strong>35 DAX measures</strong> across six
    display folders: <em>Core KPIs</em>, <em>Severe Incidents</em>, <em>Rates &amp; Ratios</em>,
    <em>Geography &amp; Time</em>, <em>Risk &amp; Users</em>, <em>Time Intelligence</em> and
    <em>Dynamic Narratives</em>. Table 3.2 highlights the principal measures.
  </p>
  <div class="tbl-cap">Table 3.2: DAX measures created (selection from 35 measures)</div>
  <table class="data-tbl compact">
    <thead><tr><th style="width:28%;">Measure Name</th><th style="width:18%;">Folder</th><th>Analytical Purpose</th></tr></thead>
    <tbody>
      <tr><td><code>Total Accidents</code></td><td>Core KPIs</td><td>Counts filtered rows in <code>Fact_Accidents</code></td></tr>
      <tr><td><code>Fatal / Injury / No Injury Accidents</code></td><td>Core KPIs</td><td>Conditional row counts for each severity class</td></tr>
      <tr><td><code>Total Killed</code>, <code>Total Injured</code>, <code>Total Casualties</code></td><td>Core KPIs</td><td>Sums fatalities, injuries and combined human toll</td></tr>
      <tr><td><code>Multi-Fatal Accidents</code></td><td>Severe Incidents</td><td>Counts crashes with 2 or more fatalities (<code>Killed &ge; 2</code>)</td></tr>
      <tr><td><code>Mass Casualty Accidents</code></td><td>Severe Incidents</td><td>Counts severe incidents with 5+ total casualties</td></tr>
      <tr><td><code>Avg Risk Index</code></td><td>Severe Incidents</td><td>Average weighted score (<code>10&times;Killed + 2&times;Injured</code>) per accident</td></tr>
      <tr><td><code>Fatality Rate %</code></td><td>Rates &amp; Ratios</td><td>Safe ratio: <code>DIVIDE([Fatal Accidents], [Total Accidents], 0)</code></td></tr>
      <tr><td><code>Fatality Index vs India</code></td><td>Rates &amp; Ratios</td><td>Relative lethality multiplier against national baseline (1.00x = 18.9%)</td></tr>
      <tr><td><code>Killed per 100 Accidents</code></td><td>Rates &amp; Ratios</td><td>Deaths normalized per 100 reported incidents</td></tr>
      <tr><td><code>Evening Rush Share %</code> / <code>Nighttime Share %</code></td><td>Geography &amp; Time</td><td>Share of crashes in 17:00&ndash;19:00 and 18:00&ndash;05:00 windows</td></tr>
      <tr><td><code>Peak Hour Label</code>, <code>Top City</code>, <code>Most Lethal City</code></td><td>Geography &amp; Time</td><td>Dynamic <code>TOPN</code> labels reacting to all active filters</td></tr>
      <tr><td><code>Over-speeding / Two-Wheeler Share %</code></td><td>Risk &amp; Users</td><td>Proportion of accidents driven by top cause / user group</td></tr>
      <tr><td><code>Accidents YoY %</code></td><td>Time Intelligence</td><td>Year-over-year percentage change via <code>SAMEPERIODLASTYEAR</code></td></tr>
      <tr><td><code>Dynamic Executive Insight</code></td><td>Dynamic Narratives</td><td>Auto-generated summary sentence updated live on every slicer change</td></tr>
    </tbody>
  </table>

  <p style="margin-top:4px;margin-bottom:2px;"><strong>Sample DAX formulas from <code>_Measures.tmdl</code>:</strong></p>
  <pre class="code-box">Fatality Rate % = DIVIDE( [Fatal Accidents], [Total Accidents], 0 )

India Avg Fatality Rate % =
    CALCULATE( [Fatality Rate %], ALL( Dim_City ), ALL( Fact_Accidents[City] ) )

Fatality Index vs India = DIVIDE( [Fatality Rate %], [India Avg Fatality Rate %], 0 )

Dynamic Executive Insight =
    VAR _Acc = FORMAT([Total Accidents], "#,0")   VAR _Kill = FORMAT([Total Killed], "#,0")
    VAR _Rate = FORMAT([Fatality Rate %], "0.0%")
    RETURN "Current selection: " &amp; _Acc &amp; " accidents &amp; " &amp; _Kill &amp; " deaths (" &amp; _Rate &amp;
           " fatal rate). Highest volume: " &amp; [Top City] &amp; " | Most lethal: " &amp; [Most Lethal City]</pre>
  </div>
""", page_label="9"))

# ===========================================================================
# PAGE 10: 3.4 Creating the Visualizations (Table 3.3)
# ===========================================================================
pages.append(page_shell("""
  <h2>3.4 Creating the Visualizations</h2>
  <p>
    Visuals were designed and arranged across <strong>six focused report pages</strong> containing a
    total of <strong>75 visuals</strong> (24 dropdown slicers, 22 KPI/narrative cards, 6 header text
    boxes and 23 analytical charts, maps and tables). Every chart type was selected according to best
    visualization practice: lines for temporal trends, donuts for part-to-whole splits with few
    categories, horizontal bars for ranking text categories, combo charts for dual-scale volume vs.
    rate comparisons, a bubble map for geographic patterns, matrices for two-dimensional density, and a
    Decomposition Tree for interactive root-cause exploration. Table 3.3 documents all six pages.
  </p>
  <div class="tbl-cap">Table 3.3: Visuals used across the six dashboard pages</div>
  <table class="data-tbl compact">
    <thead>
      <tr>
        <th style="width:20%;">Dashboard Page</th>
        <th style="width:28%;">Visual Types (Count)</th>
        <th>Primary Fields / Measures &amp; Purpose</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Executive Overview</strong><br/><em>(14 visuals)</em></td>
        <td>Header (1), Slicers (4), KPI Cards (5), Line Chart, Donut Chart, Clustered Bar Charts (3)</td>
        <td>Year, Region, Severity, Road Type slicers; Total, Fatal, Killed, Injured, Fatality Rate % KPIs; Monthly Trend (2023&ndash;2024); Severity donut; Primary Cause, Road Type &amp; Accident Outcome bars</td>
      </tr>
      <tr>
        <td><strong>2. India Map &amp; Regions</strong><br/><em>(12 visuals)</em></td>
        <td>Header (1), Slicers (4), KPI Cards (4), Bubble Map, Combo Chart, Clustered Bar Chart</td>
        <td>Regions/States/Cities covered &amp; Highest Risk Region KPIs; India city bubble map (<code>Lat/Lon</code>, size = Killed, legend = Safety Tier); Region Volume vs. Fatality Rate % combo; State/UT lethality bar</td>
      </tr>
      <tr>
        <td><strong>3. City Scorecard</strong><br/><em>(12 visuals)</em></td>
        <td>Header (1), Slicers (4), KPI Cards (4), Clustered Bar, Scatter Chart, Table (<code>tableEx</code>)</td>
        <td>Top City, Most Lethal City, Multi-Fatal (2+) &amp; Casualties/Accident KPIs; Cities ranked by Fatality Rate %; Volume vs. Fatality Rate % risk matrix (bubble = Killed); sortable 50-city scorecard with Index &amp; Risk Score</td>
      </tr>
      <tr>
        <td><strong>4. Time &amp; Seasons</strong><br/><em>(14 visuals)</em></td>
        <td>Header (1), Slicers (4), KPI Cards (4), Stacked Column (<code>columnChart</code>), Clustered Column, Line, Donut, Matrix</td>
        <td>Peak Hour, Evening Rush %, Nighttime % &amp; Avg Daily KPIs; Hour &times; Severity stacked columns (00:00&ndash;23:00); Indian Season column chart; 2023 vs. 2024 YoY trend; Day/Night donut; Day &times; Time Band pivot matrix</td>
      </tr>
      <tr>
        <td><strong>5. Risk Factors &amp; Users</strong><br/><em>(14 visuals)</em></td>
        <td>Header (1), Slicers (4), KPI Cards (4), Combo Charts (2), 100% Stacked Bar, Clustered Bar, Matrix</td>
        <td>Over-speeding %, Two-Wheeler %, Mass Casualty (5+) &amp; Killed/100 KPIs; Road User &amp; Weather combo charts (Volume + Fatal %); Cause &times; Severity 100% bar; Casualty Group bar; Junction &times; Congestion matrix</td>
      </tr>
      <tr>
        <td><strong>6. AI Explorer</strong><br/><em>(8 visuals)</em></td>
        <td>Header (1), Slicers (4), Narrative Card (1), Decomposition Tree, Table (<code>tableEx</code>)</td>
        <td>Live <code>Dynamic Executive Insight</code> banner; AI root-cause Decomposition Tree analysing <code>Total Killed</code> across 9 drill dimensions; High-Risk Cause &times; Road User &times; Road Type combinations table</td>
      </tr>
    </tbody>
  </table>
  <p style="margin-top:8px;">
    <strong>Resolution of Built-in Visual Compatibility:</strong> During testing in Power BI Desktop,
    Page 4&rsquo;s hourly stacked column chart initially raised <code>CustomVisualNotFound: stackedColumnChart</code>
    because Power BI&rsquo;s native stacked column visual uses the internal type name <code>columnChart</code>.
    The visual was replaced cleanly with the native Stacked Column Chart bound to
    <code>Dim_Hour[HourLabel]</code>, <code>_Measures[Total Accidents]</code> and
    <code>Fact_Accidents[Severity]</code>, restoring full stacked rendering without altering any other
    page styling.
  </p>
""", page_label="10"))

# ===========================================================================
# PAGE 11: 3.5 Filters, Slicers and Interactions, 3.6 Formatting & Theme
# ===========================================================================
pages.append(page_shell("""
  <h2>3.5 Filters, Slicers and Interactions</h2>
  <p>
    Every report page features four top-row dropdown slicers aligned identically (<code>y = 70 px</code>,
    <code>h = 60 px</code>) to keep filter controls compact yet fully unclipped. Slicers were tailored to
    each page&rsquo;s analytical question:
  </p>
  <ul>
    <li><strong>Global context slicers:</strong> <code>Year</code> (2023 / 2024) and <code>Region</code>
        (North, South, West, Central, East) appear consistently on most pages so users can compare
        periods and geographic zones effortlessly.</li>
    <li><strong>Analytical drill slicers:</strong> <code>Severity</code>, <code>Road Type</code>,
        <code>State</code>, <code>City Safety Tier</code>, <code>Traffic Congestion</code>,
        <code>Cause</code> and <code>Junction Type</code> let investigators isolate specific crash
        profiles (for example, Fatal Over-speeding accidents on National Highways in North India).</li>
    <li><strong>Cross-filtering and cross-highlighting:</strong> Clicking any bar, donut slice, map bubble
        or matrix cell dynamically cross-filters all companion visuals on that page, including the
        dynamic KPI labels (<code>Top City</code>, <code>Most Lethal City</code>, <code>Peak Hour Label</code>)
        and the live executive narrative sentence on Page 6.</li>
    <li><strong>AI Decomposition Tree interaction:</strong> Users click the <code>+</code> icon beside
        <code>Total Killed</code> (34,441) and select either any specific attribute or <em>High value</em>
        for AI-guided identification of the single largest fatality driver at each level.</li>
  </ul>

  <h2>3.6 Formatting, Theme and Publishing</h2>
  <p>
    Visual consistency across all 75 visuals was enforced through a custom JSON theme file
    (<code>RoadSafetyTheme_v2.json</code>) registered under <code>StaticResources/RegisteredResources</code>
    and referenced in <code>definition/report.json</code>. The theme defines:
  </p>
  <ul>
    <li><strong>Colour Palette:</strong> Deep Navy (<code>#0F2942</code>) for headers and primary volume,
        Crimson Red (<code>#C0392B</code>) for Fatal severity and critical alerts, Amber
        (<code>#D97706</code>) for Injury severity, Teal (<code>#0D9488</code>) for low-lethality
        benchmarks, Steel Blue (<code>#2563EB</code>) for secondary series and Slate Gray
        (<code>#64748B</code>) for No Injury incidents.</li>
    <li><strong>Typography &amp; Surface Design:</strong> Clean <code>Segoe UI Semibold</code> titles and
        20 pt callout values, white rounded visual containers with light borders (<code>#E2E8F0</code>)
        and subtle outer drop shadows over a soft neutral canvas (<code>#F1F5F9</code>).</li>
    <li><strong>User Customisation &amp; Export:</strong> After loading data in Power BI Desktop, bar
        series colours were further tuned for strong visual distinction (e.g., burgundy for Cause, warm
        bronze for Road Type, deep slate-teal for Outcome, forest green for State lethality, royal blue
        for City lethality, and crisp warm gold matrix headers), and the legacy Bing Map visual was
        enabled via <em>File &rarr; Options &rarr; Global &rarr; Security &rarr; Use Map and Filled Map
        visuals</em>. The final deliverable is saved as both a source-friendly <code>.pbip</code> project
        and a standalone <code>.pbix</code> workbook ready for submission or publishing via
        <em>Home &rarr; Publish</em> to the Power BI Service.</li>
  </ul>
""", page_label="11"))

# ===========================================================================
# PAGE 12: CHAPTER 4 RESULTS AND DISCUSSION — Figs 4.1 & 4.2
# ===========================================================================
pages.append(page_shell(f"""
  <h1 class="ch-title">CHAPTER 4: RESULTS AND DISCUSSION</h1>
  <h2>4.1 Dashboard Output</h2>
  <p>
    The completed Power BI dashboard comprises six interactive pages presenting a complete 360-degree
    view of Indian road accidents across 2023&ndash;2024. Figures 4.1 through 4.6 present the actual
    rendered screenshots exported directly from Power BI Desktop after data refresh and colour
    customisation. All KPIs, charts, maps and tables reflect the full dataset of <strong>163,271
    accidents</strong>.
  </p>
  <div class="shot-card">
    <img src="{SHOT_P1}" alt="Executive Overview"/>
  </div>
  <div class="fig-cap">Figure 4.1: Final dashboard &ndash; Executive Overview page</div>

  <div class="shot-card">
    <img src="{SHOT_P2}" alt="India Map and Regions"/>
  </div>
  <div class="fig-cap">Figure 4.2: Geographic Intelligence &ndash; India Map, Regions &amp; States page</div>
""", page_label="12"))

# ===========================================================================
# PAGE 13: Figs 4.3 & 4.4
# ===========================================================================
pages.append(page_shell(f"""
  <div class="shot-card tall">
    <img src="{SHOT_P3}" alt="City Safety Scorecard"/>
  </div>
  <div class="fig-cap">Figure 4.3: City Safety Scorecard &ndash; Volume vs Lethality Matrix page</div>

  <div class="shot-card tall" style="margin-top:8px;">
    <img src="{SHOT_P4}" alt="Time and Seasons"/>
  </div>
  <div class="fig-cap">Figure 4.4: Temporal, Seasonal &amp; Day/Night Patterns page</div>
  <p style="margin-top:8px;font-size:9.8pt;line-height:1.38;color:#334155;">
    <em>Observations from Pages 3 and 4:</em> In Figure 4.3, Delhi clearly separates on the horizontal
    axis (11,491 accidents), whereas Ludhiana (70.4%), Amritsar (64.3%), Asansol Durgapur (60.7%) and
    Jamshedpur (60.7%) cluster at the top-left of the Risk Matrix. Figure 4.4 displays the completed
    24-hour stacked column distribution (<code>Fatal</code> / <code>Injury</code> / <code>No Injury</code>),
    confirming the dramatic afternoon-to-evening escalation peaking at 18:00 (12,525 accidents), the
    4-month monsoon peak (54,732 accidents), and near-identical monthly seasonality between 2023 and 2024.
  </p>
""", page_label="13"))

# ===========================================================================
# PAGE 14: Figs 4.5 & 4.6
# ===========================================================================
pages.append(page_shell(f"""
  <div class="shot-card tall">
    <img src="{SHOT_P5}" alt="Risk Factors and Users"/>
  </div>
  <div class="fig-cap">Figure 4.5: Risk Factors, Causes &amp; Vulnerable Road Users page</div>

  <div class="shot-card tall" style="margin-top:8px;">
    <img src="{SHOT_P6}" alt="Interactive AI Explorer"/>
  </div>
  <div class="fig-cap">Figure 4.6: Interactive AI Explorer &ndash; Decomposition Tree &amp; Auto-Insights page</div>
  <p style="margin-top:8px;font-size:9.8pt;line-height:1.38;color:#334155;">
    <em>Observations from Pages 5 and 6:</em> Figure 4.5 highlights the inverse curve in the Road User
    combo chart: Two-Wheelers dominate volume (81,437 accidents), yet fatality rate rises steadily for
    heavier and unprotected categories, peaking at Other NMT incl. e-rickshaws (36.1%). The 100% stacked
    bar shows Jumping Red Light (24.9%) and Drunk Driving (24.0%) carrying noticeably higher fatal shares
    than Over-speeding (17.4%). Figure 4.6 presents the live auto-generated insight card and the root
    node of the AI Decomposition Tree (<code>Total Killed: 34,441</code>) ready for interactive
    multi-level expansion beside the ranked Cause &times; Road User &times; Road Type table.
  </p>
""", page_label="14"))

# ===========================================================================
# PAGE 15: 4.2 Key Insights + Fig 4.7 (3-panel SVG summary chart)
# ===========================================================================
pages.append(page_shell(f"""
  <div class="tight">
  <h2>4.2 Key Insights</h2>
  <p>
    The quantitative findings below were read directly from Figures 4.1 to 4.6 and cross-verified
    against the raw source dataset (<code>DV Data Set.csv</code>, <em>n</em> = 163,271 accidents):
  </p>
  <ul>
    <li><strong>Overall Scale &amp; Human Toll:</strong> Total accidents reached <strong>163,271</strong>
        (81,144 in 2023 and 82,127 in 2024, a <strong>+1.2% YoY</strong> increase), averaging
        <strong>223.4 accidents per day</strong>. Incidents resulted in <strong>34,441 deaths</strong>
        and <strong>148,532 injuries</strong> (182,973 total casualties), giving an overall fatal
        accident rate of <strong>18.9%</strong> (30,875 fatal crashes; <strong>21.1 deaths per 100
        accidents</strong>; average weighted Risk Index <strong>3.93</strong>).</li>
    <li><strong>Severe Incident Profile:</strong> Exactly <strong>2,965 multi-fatal accidents</strong>
        (2+ deaths) and <strong>3,838 mass-casualty accidents</strong> (5+ total casualties) occurred.
        Broken down by outcome, 67,338 were Injury Only (41.2%), 65,058 No Injury (39.8%), 16,050 Fatal
        Only (9.8%) and 14,825 Fatal + Injury (9.1%).</li>
    <li><strong>North vs. South Lethality Paradox:</strong> South India recorded the largest share of
        crashes (<strong>68,519; 42.0%</strong>), more than double North India (<strong>30,774;
        18.8%</strong>). Yet North India suffered a <strong>2.8&times; higher fatality rate (33.2% vs.
        11.9%)</strong> and <strong>more total fatalities (11,445 vs. 9,039)</strong>. East India
        follows closely in lethality (30.6%), while Central India matches the South (12.1%).</li>
    <li><strong>Stark City &amp; State Divide:</strong> <strong>Delhi</strong> leads in volume (11,491
        accidents; 3,008 killed; 23.3% fatal, 1.23x India index), followed by Bengaluru (9,743; 16.6%)
        and Jabalpur (8,133; 12.5%). By lethality, <strong>Ludhiana (70.4%)</strong>, <strong>Amritsar
        (64.3%)</strong>, <strong>Asansol Durgapur (60.7%)</strong>, <strong>Jamshedpur (60.7%)</strong>
        and <strong>Dhanbad (59.8%)</strong> are over 10&times; deadlier per crash than <strong>Kochi
        (5.3%)</strong>, Thiruvananthapuram (6.2%) or Kozhikode (6.2%). At state level, Punjab (69.2%),
        Jharkhand (60.2%) and Bihar (50.4%) top lethality, while Uttar Pradesh records the most total
        deaths (6,718).</li>
    <li><strong>Peak Risk Windows:</strong> The evening rush (<strong>17:00&ndash;19:00</strong>) drives
        <strong>21.7%</strong> of all accidents (35,353), peaking at <strong>18:00 (12,525 crashes)</strong>
        &mdash; <strong>6.8&times;</strong> the 03:00 trough (1,843). Daytime (06:00&ndash;17:00) accounts
        for 60.8% (99,342) and nighttime (18:00&ndash;05:00) for 39.2% (63,929). By Indian season,
        Monsoon records 54,732 crashes (4 months), Summer 40,762 (3 months), Winter 40,654 (3 months)
        and Post-Monsoon 27,123 (2 months).</li>
    <li><strong>Causes, Vulnerable Users &amp; Environment:</strong> <strong>Over-speeding</strong>
        drives <strong>68.6%</strong> of crashes (112,021; 21,748 killed), whereas <strong>Jumping Red
        Light (24.9%)</strong> and <strong>Drunk Driving (24.0%)</strong> carry the highest fatal rates.
        <strong>Two-Wheelers (49.9%)</strong> and <strong>Pedestrians (27.2%)</strong> together comprise
        <strong>77.1%</strong> of victims; <strong>Other NMT (incl. e-rickshaws)</strong> shows the
        highest fatality rate (<strong>36.1%</strong>). Conversely, fatality rates remain nearly flat
        across weather (18.5%&ndash;19.0%), road types (18.9%&ndash;19.0%) and congestion levels
        (18.8%&ndash;19.0%), confirming that speed, vehicle vulnerability and city-level safety
        infrastructure are the decisive drivers.</li>
  </ul>
  <div style="margin-top:4px;">{SVG_INSIGHTS}</div>
  <div class="fig-cap" style="margin-top:2px;">Figure 4.7: Insights summary &ndash; (a) road user share, (b) top lethal states, (c) regional fatality rate</div>
  </div>
""", page_label="15"))

# ===========================================================================
# PAGE 16: 4.3 Testing and Validation (Table 4.1, TC01–TC10)
# ===========================================================================
pages.append(page_shell("""
  <h2>4.3 Testing and Validation</h2>
  <p>
    Every figure displayed on the Power BI dashboard was systematically validated against independent
    Python calculations performed directly on <code>DV Data Set.csv</code>. Automated structural checks
    also confirmed zero JSON syntax errors, zero missing table/column references, zero visual overlaps
    inside the 1280 &times; 720 px canvas and zero circular DAX dependencies. Table 4.1 documents the
    ten test cases executed and their outcomes.
  </p>
  <div class="tbl-cap">Table 4.1: Dashboard test cases and results</div>
  <table class="data-tbl compact">
    <thead>
      <tr>
        <th style="width:7%;">ID</th>
        <th style="width:27%;">Test Description</th>
        <th style="width:27%;">Expected Result (CSV / Spec)</th>
        <th style="width:29%;">Actual Result (Power BI)</th>
        <th style="width:10%;">Status</th>
      </tr>
    </thead>
    <tbody>
      <tr><td class="tc">TC01</td><td>Load source CSV &amp; check uniqueness</td><td>163,271 rows; 0 nulls; 0 duplicate IDs</td><td>1,63,271 total on City Scorecard &amp; matrices</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC02</td><td>Core KPI cards on Page 1</td><td>30,875 fatal; 34,441 killed; 148,532 injured; 18.9% rate</td><td>Cards show 31K, 34K, 149K, 18.9% (exact in tables)</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC03</td><td><code>Dim_City</code> mapping completeness</td><td>All 50 cities mapped to 19 States/UTs &amp; 5 regions</td><td>Cards show 5 Regions, 19 States/UTs, 50 Cities</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC04</td><td>India bubble map rendering</td><td>All 50 city bubbles plotted across India coordinates</td><td>50 bubbles sized by Killed, coloured by Safety Tier</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC05</td><td>City lethality extremes (Page 3)</td><td>Delhi = max vol (11,491); Ludhiana = max rate (70.4%)</td><td>KPI cards show Delhi &amp; Ludhiana; 2,965 multi-fatal</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC06</td><td>Chronological sorting of months</td><td>Jan 2023 &rarr; Dec 2024 in order (not alphabetical)</td><td>Line chart axis sorted chronologically across 24 months</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC07</td><td>Hourly stacked column visual (Page 4)</td><td>00:00&ndash;23:00 stacked by Severity; peak = 18:00</td><td>Native <code>columnChart</code> renders 24 bars; peak = 18:00</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC08</td><td>Circular dependency elimination</td><td>Refresh completes cleanly with no DAX loop error</td><td><code>Severity Order</code> loaded in M; zero refresh errors</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC09</td><td>Risk &amp; severe counts (Page 5)</td><td>OS = 68.6%; 2W = 49.9%; Mass Cas = 3,838; K/100 = 21.1</td><td>All 4 KPI cards match exact source calculations</td><td class="tc pass">Pass</td></tr>
      <tr><td class="tc">TC10</td><td>Dynamic narrative &amp; AI tree (Page 6)</td><td>Insight text matches KPIs; root node = 34,441 killed</td><td>Banner matches 163,271 / 34,441; tree ready to drill</td><td class="tc pass">Pass</td></tr>
    </tbody>
  </table>
  <p style="margin-top:10px;">
    <strong>Indian Number Formatting Verification:</strong> Note that Power BI displays large totals in
    the regional Indian numbering format (<code>1,63,271</code> and <code>1,48,532</code>) inside table
    views and abbreviated SI units (<code>163K</code>, <code>34K</code>, <code>149K</code>) inside KPI
    cards &mdash; both reconcile identically with the underlying dataset counts.
  </p>
""", page_label="16"))

# ===========================================================================
# PAGE 17: 4.4 Discussion, 4.5 Limitations, 4.6 CO Attainment
# ===========================================================================
pages.append(page_shell("""
  <div class="tight">
  <h2>4.4 Discussion</h2>
  <h3>4.4.1 Achievement of Objectives</h3>
  <p>
    Objective 1 was achieved by applying perceptual hierarchy, restrained semantic colour palettes and
    clean card-based layouts throughout Sections 1.2 and 2.6. Objective 2 was fulfilled via the
    parameterised Power Query pipeline and automated Python profiling documented in Sections 2.3 and 3.2.
    Objective 3 was met through the three-dimension star schema (<code>Dim_City</code>,
    <code>Dim_Date</code>, <code>Dim_Hour</code>) and 35 DAX measures in Section 3.3. Objective 4 was
    realised by constructing six interactive report pages with 75 visuals, an India map and an AI
    Decomposition Tree (Sections 3.4&ndash;3.6). Objective 5 was fulfilled by ten passing test cases
    (Table 4.1), quantitative findings (Section 4.2) and this complete technical report.
  </p>

  <h3>4.4.2 Challenges Faced and Solutions</h3>
  <div class="tbl-cap">Table 4.2: Challenges faced and solutions</div>
  <table class="data-tbl compact">
    <thead><tr><th style="width:38%;">Challenge</th><th>How it was resolved</th></tr></thead>
    <tbody>
      <tr><td>Circular DAX dependency between <code>Severity</code> and <code>Severity Order</code></td><td>Moved <code>Severity Order</code> calculation into Power Query (M) so it loads as a physical source column before DAX evaluation</td></tr>
      <tr><td><code>MapVisualNotEnabled</code> error on Page 2</td><td>Enabled <em>Use Map and Filled Map visuals</em> under Power BI <em>Options &rarr; Global &rarr; Security</em> and restarted Power BI Desktop</td></tr>
      <tr><td><code>CustomVisualNotFound: stackedColumnChart</code> on Page 4</td><td>Replaced the misnamed visual placeholder with Power BI&rsquo;s native Stacked Column Chart (<code>columnChart</code>) bound to <code>HourLabel</code>, <code>Total Accidents</code> and <code>Severity</code></td></tr>
      <tr><td>Missing geographic hierarchy in raw CSV</td><td>Engineered <code>Dim_City</code> with all 50 cities mapped to 19 States/UTs, 5 regions, Safety Tiers and exact latitude/longitude</td></tr>
      <tr><td>Misleading alphabetical sorting of months and weekdays</td><td>Added numeric hidden sort columns (<code>MonthYearSort</code>, <code>DayOfWeekNum</code>, <code>SeasonSort</code>) and configured <em>Sort by column</em></td></tr>
      <tr><td>Duplicate category labels &amp; clipped dropdown slicers</td><td>Increased slicer height to 60 px, disabled KPI <code>categoryLabels</code> in theme JSON and used crisp visual titles</td></tr>
    </tbody>
  </table>

  <h2>4.5 Limitations</h2>
  <ul>
    <li>Data reflects a static two-year historical snapshot (2023&ndash;2024) without live police-feed streaming.</li>
    <li>Lack of per-city population or registered-vehicle denominators prevents calculating crash rates per capita.</li>
    <li><code>Others</code> represents 22.7% of causes without sub-cause breakdown (e.g., tyre burst, pothole, stray cattle).</li>
    <li>The Bing Map visual requires an active internet connection to load background map tiles during demos.</li>
  </ul>

  <h2>4.6 Course Outcome Attainment (Self-Assessment)</h2>
  <div class="tbl-cap">Table 4.3: Course Outcome attainment (self-assessment)</div>
  <table class="data-tbl compact">
    <thead><tr><th style="width:12%;">CO</th><th>Evidence in this report</th><th style="width:16%;">Section</th></tr></thead>
    <tbody>
      <tr><td class="tc">CO1</td><td>12+ distinct chart types, India bubble map, matrices and 6-page dashboard in Power BI</td><td class="tc">3.4, 3.5</td></tr>
      <tr><td class="tc">CO2</td><td>Real-world Indian road safety analytics system built on 163,271 records with star schema &amp; DAX</td><td class="tc">Chapters 2, 3</td></tr>
      <tr><td class="tc">CO3</td><td>Quantitative insights, 10 passing validation tests, SDG mapping and written report</td><td class="tc">Chapter 4</td></tr>
    </tbody>
  </table>
  </div>
""", page_label="17"))

# ===========================================================================
# PAGE 18: CHAPTER 5 CONCLUSION AND FUTURE SCOPE
# ===========================================================================
pages.append(page_shell("""
  <div class="tight">
  <h1 class="ch-title" style="margin-bottom:8px;">CHAPTER 5: CONCLUSION AND FUTURE SCOPE</h1>
  <h2>5.1 Conclusion</h2>
  <p>
    This mini project addressed the challenge of extracting clear, actionable road-safety intelligence
    from 163,271 raw Indian accident records spanning 2023&ndash;2024. Using Microsoft Power BI Desktop
    in the modern <code>.pbip</code> / <code>.pbix</code> format, a parameterised Power Query ETL
    pipeline, a clean four-table star schema (<code>Fact_Accidents</code>, <code>Dim_City</code>,
    <code>Dim_Date</code> and <code>Dim_Hour</code>) and 35 DAX measures were engineered and delivered
    across six cohesive dashboard pages containing 75 interactive visuals.
  </p>
  <p>
    The resulting dashboards quantify both overall burden (34,441 deaths, 148,532 injuries, 18.9% fatal
    rate, +1.2% YoY accident growth) and structural disparities previously hidden inside CSV rows. Most
    notably, the platform uncovered the striking <strong>North vs. South lethality paradox</strong>
    (North India suffers a 33.2% fatal rate vs. 11.9% in the South despite fewer than half as many
    crashes), flagged <strong>Ludhiana (70.4%)</strong> and <strong>Amritsar (64.3%)</strong> as over
    10&times; deadlier per accident than <strong>Kochi (5.3%)</strong>, isolated the critical
    <strong>17:00&ndash;19:00 evening rush window</strong> (21.7% of crashes), and highlighted
    <strong>Over-speeding (68.6%)</strong>, <strong>Two-Wheelers (49.9%)</strong> and
    <strong>Pedestrians (27.2%)</strong> as the primary targets for policy intervention.
  </p>
  <p>
    All ten validation test cases passed cleanly against independent Python source checks. Beyond
    producing a presentation-ready analytical artifact, the project built hands-on proficiency in
    Power Query M scripting, dimensional modelling, circular-dependency debugging, DAX formulation,
    geospatial visualization, UI theme engineering and professional technical documentation.
  </p>

  <h2>5.2 Future Scope</h2>
  <ol>
    <li><strong>Population &amp; Vehicle Normalisation:</strong> Integrate Census population and VAHAN
        vehicle-registration datasets to compute fatalities per 100,000 inhabitants and per 10,000
        registered vehicles for fairer city rankings.</li>
    <li><strong>Predictive Safety Modelling:</strong> Connect Python/ML scripts inside Power BI (e.g.,
        gradient-boosted trees or logistic regression) to estimate crash-fatality probability by
        road type, weather, hour and user category.</li>
    <li><strong>Street-Level Black-Spot Mapping:</strong> Replace city-centroid coordinates with exact
        accident GPS latitudes/longitudes from police FIR portals (such as iRAD / eDAR) to pinpoint
        individual highway black spots.</li>
    <li><strong>Live Streaming &amp; Alerts:</strong> Link the model to an automated database or REST API
        feed via an on-premises Power BI Data Gateway with scheduled refresh and anomaly alerts when
        weekly fatalities spike above threshold.</li>
    <li><strong>Role-Based Publishing &amp; Row-Level Security (RLS):</strong> Publish to the Power BI
        Service with RLS so each State Transport Department automatically views its own jurisdiction,
        alongside a dedicated Power BI Mobile layout.</li>
    <li><strong>Cross-Tool Benchmarking:</strong> Replicate the dashboard in Tableau [11] to compare
        rendering performance, map interactivity and DAX vs. Level-of-Detail (LOD) calculations.</li>
  </ol>
  </div>
""", page_label="18"))

# ===========================================================================
# PAGE 19: REFERENCES
# ===========================================================================
pages.append(page_shell("""
  <h1 class="ch-title">REFERENCES</h1>
  <div class="refs">
    <p>[1] Microsoft, &ldquo;Power BI documentation,&rdquo; Microsoft Learn. Available: https://learn.microsoft.com/power-bi/</p>
    <p>[2] E. O&rsquo;Connor, <em>Microsoft Power BI Dashboards Step by Step</em>. Microsoft Press, 2019.</p>
    <p>[3] S. Few, <em>Information Dashboard Design: Displaying Data for At-a-Glance Monitoring</em>, 2nd ed. Analytics Press, 2013.</p>
    <p>[4] C. N. Knaflic, <em>Storytelling with Data: A Data Visualization Guide for Business Professionals</em>. Wiley, 2015.</p>
    <p>[5] M. Russo and A. Ferrari, <em>The Definitive Guide to DAX</em>, 2nd ed. Microsoft Press, 2019.</p>
    <p>[6] Microsoft, &ldquo;Power Query M formula language reference,&rdquo; Microsoft Learn. Available: https://learn.microsoft.com/powerquery-m/</p>
    <p>[7] Ministry of Road Transport and Highways (MoRTH), &ldquo;Road Accidents in India,&rdquo; Transport Research Wing, Government of India, New Delhi.</p>
    <p>[8] Microsoft, &ldquo;Decomposition tree visual in Power BI,&rdquo; Microsoft Learn. Available: https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-decomposition-tree</p>
    <p>[9] Microsoft, &ldquo;Power BI Desktop projects (PBIP),&rdquo; Microsoft Learn. Available: https://learn.microsoft.com/power-bi/developer/projects/projects-overview</p>
    <p>[10] Visvesvaraya Technological University, &ldquo;Data Visualization Lab (BAIL504) Syllabus,&rdquo; Belagavi, 2024.</p>
    <p>[11] Tableau, &ldquo;Get Started Tutorial.&rdquo; Available: https://www.tableau.com/learn/training</p>
  </div>
""", page_label="19"))

# ===========================================================================
# PAGE 20: SUSTAINABLE DEVELOPMENT GOALS (Table A.1 + start of Justification)
# ===========================================================================
pages.append(page_shell("""
  <h1 class="ch-title">SUSTAINABLE DEVELOPMENT GOALS</h1>
  <h2>Introduction</h2>
  <p>
    This section explains how the project <em>India Road Accidents Monitoring and Analytics Dashboard
    using Power BI</em> aligns with and contributes to the United Nations Sustainable Development Goals
    (SDGs). Only the SDGs directly relevant to road safety, resilient transport infrastructure and
    evidence-based public governance are mapped, together with the specific targets supported by the
    dashboard&rsquo;s analytical features.
  </p>
  <h2>SDGs and Targets Addressed</h2>
  <p>Table A.1 maps the project to four directly relevant UN SDG targets.</p>
  <div class="tbl-cap">Table A.1: Mapping of the project to Sustainable Development Goals</div>
  <table class="data-tbl compact">
    <thead>
      <tr>
        <th style="width:6%;">Sl.</th>
        <th style="width:22%;">SDG Number &amp; Goal</th>
        <th style="width:36%;">Target No. and Description</th>
        <th>Contribution of the Project</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="tc">1</td>
        <td><strong>SDG 3:</strong> Good Health and Well-being</td>
        <td><strong>3.6:</strong> By 2020/2030, halve the number of global deaths and injuries from road traffic accidents.</td>
        <td>Quantifies 34,441 deaths &amp; 148,532 injuries, pinpointing lethal states (Punjab 69.2%), speed-related crashes (68.6%) and peak hours (17:00&ndash;19:00) for targeted enforcement.</td>
      </tr>
      <tr>
        <td class="tc">2</td>
        <td><strong>SDG 11:</strong> Sustainable Cities and Communities</td>
        <td><strong>11.2:</strong> Provide access to safe, affordable, accessible and sustainable transport systems for all, improving road safety.</td>
        <td>Benchmarks 50 Indian cities via the Safety Scorecard, India bubble map and vulnerable-user analysis (Two-Wheelers &amp; Pedestrians = 77.1%; Other NMT = 36.1% fatal rate).</td>
      </tr>
      <tr>
        <td class="tc">3</td>
        <td><strong>SDG 9:</strong> Industry, Innovation and Infrastructure</td>
        <td><strong>9.1:</strong> Develop quality, reliable, sustainable and resilient infrastructure to support economic development and human well-being.</td>
        <td>Evaluates accident distribution and lethality across National Highways, State Highways, Urban Arterials, Local Roads and five junction types (Straight Road = 98,005 crashes).</td>
      </tr>
      <tr>
        <td class="tc">4</td>
        <td><strong>SDG 16:</strong> Peace, Justice and Strong Institutions</td>
        <td><strong>16.6:</strong> Develop effective, accountable and transparent institutions at all levels.</td>
        <td>Unifies 163,271 records in one audited, repeatable dashboard with 10 passing validation checks, supporting transparent, evidence-based traffic policy decisions.</td>
      </tr>
    </tbody>
  </table>

  <h2>Justification of Mapping</h2>
  <p>
    <strong>[SDG 3: Good Health and Well-being &ndash; Target 3.6]</strong> The Executive Overview, City
    Scorecard and Risk Factors pages directly support Target 3.6 by turning 163,271 raw crash logs into
    actionable fatality indicators (18.9% overall fatal rate, 2,965 multi-fatal events and 3,838
    mass-casualty crashes). Highlighting that Over-speeding causes 68.6% of crashes and Jumping Red
    Light carries a 24.9% fatality rate guides targeted speed enforcement, trauma-care readiness and
    evening-rush patrolling (17:00&ndash;19:00).
  </p>
""", page_label="20"))

# ===========================================================================
# PAGE 21: SDG Justification (continued)
# ===========================================================================
pages.append(page_shell("""
  <p style="margin-top:4px;">
    <strong>[SDG 11: Sustainable Cities and Communities &ndash; Target 11.2]</strong> Through the India
    Map, 50-city Safety Scorecard and Road User combo chart, the project demonstrates why safe urban
    mobility must prioritise vulnerable road users. Two-Wheelers (49.9%) and Pedestrians (27.2%)
    account for more than three-quarters of all crashes, while Other NMT including e-rickshaws suffers
    the highest fatality rate (36.1%). Contrasting high-lethality cities such as Ludhiana (70.4%) and
    Amritsar (64.3%) against lower-lethality peers like Kochi (5.3%) encourages adoption of safer
    crossing infrastructure, protected bike lanes and dedicated pedestrian zones.
  </p>
  <p>
    <strong>[SDG 9: Industry, Innovation and Infrastructure &ndash; Target 9.1]</strong> By profiling
    49,057 National Highway crashes, 45,577 Urban Arterial crashes and junction layouts (98,005 Straight
    Road incidents; 22,884 Four-arm Junction; 22,779 T-Junction) alongside modern open-format Power BI
    engineering (<code>.pbip</code>, TMDL, PBIR and AI Decomposition Tree), the project illustrates how
    scalable analytics infrastructure helps transport planners prioritise road-geometry upgrades and
    traffic calming.
  </p>
  <p>
    <strong>[SDG 16: Peace, Justice and Strong Institutions &ndash; Target 16.6]</strong> Consolidating
    163,271 records across 19 States/UTs into one validated, transparent reporting platform ensures that
    every department reads identical, source-verified metrics. The ten automated and manual test cases
    (Table 4.1) demonstrate accountability and reproducibility, while the proposed future row-level
    security model (Section 5.2) prepares the solution for institutional governance across multiple
    state agencies.
  </p>
  <p style="margin-top:14px;">
    <em>Note:</em> This dashboard is an academic prototype built on a static 2023&ndash;2024 dataset;
    therefore, these SDG contributions are analytical enablers intended to inform policy and have not
    yet been measured in live municipal or enforcement deployments.
  </p>
""", page_label="21"))

# ===========================================================================
# Assemble full HTML document
# ===========================================================================
CSS = """
@page {
  size: A4;
  margin: 0;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  font-family: "Times New Roman", Georgia, serif;
  color: #000000;
  font-size: 11.2pt;
  line-height: 1.48;
  background: #FFFFFF;
}
.sheet {
  width: 210mm;
  height: 297mm;
  padding: 10mm;
  page-break-after: always;
  break-after: page;
  overflow: hidden;
  position: relative;
}
.sheet:last-child { page-break-after: auto; break-after: auto; }
.frame {
  width: 100%;
  height: 100%;
  border: 1.4pt solid #000000;
  padding: 12mm 14mm 12mm 14mm;
  position: relative;
  display: flex;
  flex-direction: column;
}
.running-hdr {
  font-size: 9.2pt;
  font-style: italic;
  text-align: center;
  color: #111111;
  border-bottom: 0.7pt solid #333333;
  padding-bottom: 3px;
  margin-bottom: 10px;
}
.content {
  flex: 1 1 auto;
  overflow: hidden;
  min-height: 0;
}
.tight p, .tight li { font-size: 10.1pt; line-height: 1.34; margin-bottom: 4.5px; }
.tight h2 { margin: 8px 0 4px; font-size: 11.4pt; }
.tight h3 { margin: 7px 0 3px; font-size: 10.4pt; }
.tight .data-tbl { font-size: 8.15pt; line-height: 1.18; margin-bottom: 3px; }
.tight .data-tbl td, .tight .data-tbl th { padding: 2.1px 4.5px; }
.tight .code-box { font-size: 6.95pt; line-height: 1.24; padding: 4px 7px; margin: 2px 0 2px; }
.tight .tbl-cap { margin: 5px 0 3px; font-size: 9.4pt; }
.p9-fit p { font-size: 9.6pt; line-height: 1.28; margin-bottom: 4px; }
.p9-fit .data-tbl { font-size: 7.9pt; line-height: 1.15; }
.p9-fit .data-tbl td, .p9-fit .data-tbl th { padding: 1.8px 4.5px; }
.p9-fit .code-box { font-size: 6.9pt; line-height: 1.24; padding: 4px 7px; }
.running-ftr {
  border-top: 0.7pt solid #333333;
  padding-top: 4px;
  margin-top: 6px;
  font-size: 9.5pt;
  display: flex;
  justify-content: space-between;
  color: #111111;
}
.running-ftr.roman {
  border-top: none;
  justify-content: center;
  font-size: 10pt;
}

/* Cover page */
.cover { text-align: center; display: flex; flex-direction: column; align-items: center; height: 100%; justify-content: space-between; padding: 6mm 0 4mm; }
.cover-top { display: flex; align-items: center; justify-content: space-between; width: 100%; gap: 8px; }
.logo-vtu { width: 28mm; height: 28mm; object-fit: contain; }
.logo-ait { width: 27mm; height: 27mm; object-fit: contain; }
.cover-uni { flex: 1; text-align: center; }
.uni-name { font-size: 12.6pt; font-weight: bold; letter-spacing: 0.1px; white-space: nowrap; }
.uni-loc { font-size: 10.5pt; margin-top: 3px; }
.cover-sub { font-size: 12pt; font-style: italic; margin-top: 6mm; }
.cover-title { font-size: 18pt; font-weight: bold; line-height: 1.24; max-width: 96%; margin-top: 2mm; }
.cover-course { font-size: 11pt; margin-top: 3mm; }
.cover-degree-lead { font-size: 10.5pt; margin-top: 1.5mm; }
.cover-degree { font-size: 13pt; font-weight: bold; margin-top: 2.5mm; }
.cover-in { font-size: 10.5pt; }
.cover-branch { font-size: 12pt; font-weight: bold; }
.cover-table { width: 82%; border-collapse: collapse; margin: 5mm auto; font-size: 11pt; }
.cover-table th { background: #DCE3F0; border: 0.8pt solid #555; padding: 5px 10px; font-weight: bold; }
.cover-table td { border: 0.8pt solid #555; padding: 5px 10px; text-align: center; }
.cover-guide-lead { font-size: 11pt; font-style: italic; margin-top: 3mm; }
.cover-guides { font-size: 11.5pt; font-weight: bold; line-height: 1.42; margin-top: 1.5mm; }
.cover-ds-wrap { margin: 3mm 0 2mm; }
.logo-ds { width: 28mm; height: 28mm; object-fit: contain; }
.cover-dept { line-height: 1.38; }
.dept-line1 { font-size: 11.5pt; font-weight: bold; }
.dept-line2 { font-size: 13pt; font-weight: bold; }
.dept-line3 { font-size: 10.5pt; font-weight: bold; }
.dept-line4 { font-size: 11pt; font-weight: bold; margin-top: 1.5mm; }

/* Certificate page */
.cert { display: flex; flex-direction: column; height: 100%; padding: 4mm 2mm; }
.cert-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.logo-ait-sm { width: 25mm; height: 25mm; object-fit: contain; }
.logo-ds-sm { width: 26mm; height: 26mm; object-fit: contain; }
.cert-college { flex: 1; text-align: center; line-height: 1.35; }
.c-name { font-size: 12.5pt; font-weight: bold; }
.c-loc { font-size: 11pt; font-weight: bold; }
.c-dept { font-size: 10.1pt; font-weight: bold; white-space: nowrap; }
.c-aff { font-size: 10pt; font-style: italic; }
.cert-heading { text-align: center; text-decoration: underline; font-size: 15pt; font-weight: bold; margin: 14mm 0 10mm; letter-spacing: 0.6px; }
.cert-body { text-align: justify; font-size: 12pt; line-height: 1.72; margin: 0 0 8mm; }
.cert-sigs-row { display: flex; justify-content: space-between; margin-top: 32mm; padding: 0 4mm; }
.sig-box { text-align: center; width: 46%; line-height: 1.45; }
.sig-name { font-size: 11pt; font-weight: bold; }
.sig-name sub { font-size: 8pt; font-weight: bold; vertical-align: baseline; }
.sig-role, .sig-dept { font-size: 10.5pt; }
.cert-hod { text-align: center; margin-top: 28mm; line-height: 1.45; }

/* Front matter & chapters */
.fm-title, .ch-title { text-align: center; font-size: 14pt; font-weight: bold; margin: 4px 0 14px; letter-spacing: 0.3px; }
h2 { font-size: 12pt; font-weight: bold; margin: 12px 0 6px; }
h3 { font-size: 11pt; font-weight: bold; font-style: italic; margin: 10px 0 5px; }
p { text-align: justify; margin: 0 0 8px; }
ul, ol { margin: 4px 0 9px; padding-left: 22px; }
li { text-align: justify; margin-bottom: 4px; }
code { font-family: "Consolas", "Courier New", monospace; font-size: 9.2pt; background: #F1F5F9; padding: 0 2px; border-radius: 2px; }
.ack-names { text-align: right; margin-top: 26mm; line-height: 1.55; font-size: 11pt; }

/* TOC */
.toc-wrap { margin-top: 4px; }
.toc-row { display: flex; align-items: baseline; font-size: 10.5pt; line-height: 1.48; }
.toc-ch { font-weight: bold; margin-top: 3px; }
.toc-sec { padding-left: 18px; }
.toc-lbl { white-space: nowrap; }
.toc-dots { flex: 1; border-bottom: 0.8pt dotted #444; margin: 0 5px; position: relative; top: -2px; }
.toc-pg { width: 22px; text-align: right; font-variant-numeric: tabular-nums; }

/* Tables */
.tbl-cap { text-align: center; font-weight: bold; font-size: 10pt; margin: 9px 0 4px; }
.fig-cap { text-align: center; font-style: italic; font-size: 9.8pt; margin: 4px 0 10px; }
.data-tbl { width: 100%; border-collapse: collapse; font-size: 9.5pt; line-height: 1.32; margin-bottom: 6px; }
.data-tbl.compact { font-size: 8.65pt; line-height: 1.26; }
.data-tbl th { background: #DCE3F0; border: 0.7pt solid #666; padding: 4.5px 6px; font-weight: bold; text-align: center; }
.data-tbl td { border: 0.7pt solid #666; padding: 4px 6px; vertical-align: top; }
.data-tbl.compact td { padding: 3.2px 5px; }
.data-tbl .tc { text-align: center; }
.pass { color: #0D6E3E; font-weight: bold; }

/* Code blocks */
.code-box {
  background: #F4F5F7;
  border: 0.6pt solid #CBD5E1;
  border-left: 2.5pt solid #0F2942;
  padding: 6px 9px;
  font-family: "Consolas", "Courier New", monospace;
  font-size: 7.7pt;
  line-height: 1.36;
  white-space: pre-wrap;
  margin: 4px 0 6px;
}

/* Dashboard screenshots */
.shot-card {
  border: 0.8pt solid #94A3B8;
  border-radius: 2px;
  padding: 2.5px;
  background: #FFFFFF;
  margin: 5px auto 2px;
  text-align: center;
}
.shot-card img {
  width: 100%;
  height: auto;
  display: block;
  max-height: 77mm;
  object-fit: contain;
}
.shot-card.tall img { max-height: 89mm; }

/* References */
.refs p { padding-left: 24px; text-indent: -24px; margin-bottom: 7px; font-size: 10.6pt; line-height: 1.46; text-align: left; }
"""

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>{REPORT_TITLE}</title>
<style>{CSS}</style>
</head>
<body>
{"".join(pages)}
</body>
</html>
"""

html_path = os.path.join(OUT_DIR, "India_Road_Accidents_Mini_Project_Report.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_doc)

print(f"Generated HTML report: {html_path} ({os.path.getsize(html_path):,} bytes, {len(pages)} pages)")
