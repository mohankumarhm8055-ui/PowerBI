import csv
import collections
import json
import os
import shutil
import uuid

SRC_BASE = r"C:\Users\GIRISH K B\.gemini\antigravity\scratch\road-accidents-powerbi"
BASE_DIR = r"C:\Users\GIRISH K B\.gemini\antigravity\scratch\road-accidents-powerbi-v2"
PROJECT_NAME = "RoadAccidentsDashboard_v2"
CSV_DEFAULT_PATH = r"C:\Users\GIRISH K B\Downloads\DV Data Set.csv"

SM_DIR = os.path.join(BASE_DIR, f"{PROJECT_NAME}.SemanticModel")
RPT_DIR = os.path.join(BASE_DIR, f"{PROJECT_NAME}.Report")

# City -> (State, Region, CityTier, Latitude, Longitude)
CITY_META = {
    "Delhi": ("Delhi", "North", "Tier-1 Metro", 28.6139, 77.2090),
    "Chandigarh": ("Chandigarh", "North", "Tier-2", 30.7333, 76.7794),
    "Amritsar": ("Punjab", "North", "Tier-2", 31.6340, 74.8723),
    "Ludhiana": ("Punjab", "North", "Tier-2", 30.9010, 75.8573),
    "Faridabad": ("Haryana", "North", "Tier-2", 28.4089, 77.3178),
    "Ghaziabad": ("Uttar Pradesh", "North", "Tier-2", 28.6692, 77.4538),
    "Meerut": ("Uttar Pradesh", "North", "Tier-2", 28.9845, 77.7064),
    "Agra": ("Uttar Pradesh", "North", "Tier-2", 27.1767, 78.0081),
    "Kanpur": ("Uttar Pradesh", "North", "Tier-2", 26.4499, 80.3319),
    "Lucknow": ("Uttar Pradesh", "North", "Tier-2", 26.8467, 80.9462),
    "Prayagraj": ("Uttar Pradesh", "North", "Tier-2", 25.4358, 81.8463),
    "Varanasi": ("Uttar Pradesh", "North", "Tier-2", 25.3176, 82.9739),
    "Srinagar": ("Jammu & Kashmir", "North", "Tier-2", 34.0837, 74.7973),

    "Bengaluru": ("Karnataka", "South", "Tier-1 Metro", 12.9716, 77.5946),
    "Chennai": ("Tamil Nadu", "South", "Tier-1 Metro", 13.0827, 80.2707),
    "Coimbatore": ("Tamil Nadu", "South", "Tier-2", 11.0168, 76.9558),
    "Madurai": ("Tamil Nadu", "South", "Tier-2", 9.9252, 78.1198),
    "Tiruchirappalli": ("Tamil Nadu", "South", "Tier-2", 10.7905, 78.7047),
    "Hyderabad": ("Telangana", "South", "Tier-1 Metro", 17.3850, 78.4867),
    "Vijayawada": ("Andhra Pradesh", "South", "Tier-2", 16.5062, 80.6480),
    "Visakhapatnam": ("Andhra Pradesh", "South", "Tier-2", 17.6868, 83.2185),
    "Kochi": ("Kerala", "South", "Tier-2", 9.9312, 76.2673),
    "Kollam": ("Kerala", "South", "Tier-2", 8.8932, 76.6141),
    "Kozhikode": ("Kerala", "South", "Tier-2", 11.2588, 75.7804),
    "Kannur": ("Kerala", "South", "Tier-2", 11.8745, 75.3704),
    "Malappuram": ("Kerala", "South", "Tier-2", 11.0510, 76.0711),
    "Thiruvananthapuram": ("Kerala", "South", "Tier-2", 8.5241, 76.9366),
    "Thrissur": ("Kerala", "South", "Tier-2", 10.5276, 76.2144),

    "Mumbai": ("Maharashtra", "West", "Tier-1 Metro", 19.0760, 72.8777),
    "Pune": ("Maharashtra", "West", "Tier-1 Metro", 18.5204, 73.8567),
    "Nagpur": ("Maharashtra", "West", "Tier-2", 21.1458, 79.0882),
    "Nashik": ("Maharashtra", "West", "Tier-2", 19.9975, 73.7898),
    "Aurangabad": ("Maharashtra", "West", "Tier-2", 19.8762, 75.3433),
    "Ahmedabad": ("Gujarat", "West", "Tier-1 Metro", 23.0225, 72.5714),
    "Surat": ("Gujarat", "West", "Tier-2", 21.1702, 72.8311),
    "Vadodara": ("Gujarat", "West", "Tier-2", 22.3072, 73.1812),
    "Rajkot": ("Gujarat", "West", "Tier-2", 22.3039, 70.8022),
    "Jaipur": ("Rajasthan", "West", "Tier-2", 26.9124, 75.7873),
    "Jodhpur": ("Rajasthan", "West", "Tier-2", 26.2389, 73.0243),
    "Kota": ("Rajasthan", "West", "Tier-2", 25.2138, 75.8648),

    "Bhopal": ("Madhya Pradesh", "Central", "Tier-2", 23.2599, 77.4126),
    "Indore": ("Madhya Pradesh", "Central", "Tier-2", 22.7196, 75.8577),
    "Jabalpur": ("Madhya Pradesh", "Central", "Tier-2", 23.1815, 79.9864),
    "Gwalior": ("Madhya Pradesh", "Central", "Tier-2", 26.2183, 78.1828),
    "Raipur": ("Chhattisgarh", "Central", "Tier-2", 21.2514, 81.6296),

    "Kolkata": ("West Bengal", "East", "Tier-1 Metro", 22.5726, 88.3639),
    "Asansol Durgapur": ("West Bengal", "East", "Tier-2", 23.6833, 86.9833),
    "Patna": ("Bihar", "East", "Tier-2", 25.5941, 85.1376),
    "Dhanbad": ("Jharkhand", "East", "Tier-2", 23.7957, 86.4304),
    "Jamshedpur": ("Jharkhand", "East", "Tier-2", 22.8046, 86.2029),
}

# Compute exact overall city fatality rates from CSV for static Safety Tier column
csv_path = os.path.join(SRC_BASE, "data", "DV Data Set.csv")
city_tot = collections.Counter()
city_fat = collections.Counter()
with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        c = r["City"]
        city_tot[c] += 1
        if r["Severity"] == "Fatal":
            city_fat[c] += 1

assert set(city_tot.keys()) == set(CITY_META.keys()), "City mismatch!"

def safety_tier(city):
    rate = city_fat[city] / city_tot[city] * 100
    if rate >= 40:
        return "Critical (≥40%)"
    if rate >= 20:
        return "High Risk (20–39%)"
    if rate >= 10:
        return "Moderate (10–19%)"
    return "Low Lethality (<10%)"

def uid(s):
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"road-acc-v2-{s}"))

def vid(s):
    return uuid.uuid5(uuid.NAMESPACE_DNS, f"road-acc-v2-vis-{s}").hex[:20]

def write_text(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)

# Reset output directory
for d in [SM_DIR, RPT_DIR]:
    if os.path.exists(d):
        shutil.rmtree(d)

os.makedirs(os.path.join(BASE_DIR, "data"), exist_ok=True)
shutil.copy2(csv_path, os.path.join(BASE_DIR, "data", "DV Data Set.csv"))

# ---------------------------------------------------------------------------
# 1. Upgraded Theme (v2: KPI duplicate label OFF, crisp slicers, clean cards)
# ---------------------------------------------------------------------------
THEME = {
    "name": "Road Safety Analytics v2",
    "dataColors": [
        "#0F2942", "#C0392B", "#D97706", "#0D9488", "#2563EB",
        "#64748B", "#7C3AED", "#E11D48", "#059669", "#F59E0B"
    ],
    "background": "#F1F5F9",
    "foreground": "#0F172A",
    "tableAccent": "#0F2942",
    "maximum": "#C0392B",
    "center": "#F59E0B",
    "minimum": "#0D9488",
    "good": "#0D9488",
    "neutral": "#D97706",
    "bad": "#C0392B",
    "textClasses": {
        "callout": {"fontSize": 20, "fontFace": "Segoe UI Semibold", "color": "#0F2942"},
        "title": {"fontSize": 10.5, "fontFace": "Segoe UI Semibold", "color": "#0F2942"},
        "header": {"fontSize": 9.5, "fontFace": "Segoe UI Semibold", "color": "#334155"},
        "label": {"fontSize": 8.5, "fontFace": "Segoe UI", "color": "#475569"}
    },
    "visualStyles": {
        "*": {
            "*": {
                "background": [{"show": True, "color": {"solid": {"color": "#FFFFFF"}}, "transparency": 0}],
                "border": [{"show": True, "color": {"solid": {"color": "#E2E8F0"}}, "radius": 8}],
                "dropShadow": [{"show": True, "color": {"solid": {"color": "#CBD5E1"}}, "position": "Outer", "preset": "BottomRight"}],
                "title": [{"show": True, "fontColor": {"solid": {"color": "#0F2942"}}, "fontSize": 10.5, "fontFamily": "Segoe UI Semibold", "alignment": "left"}],
                "padding": [{"top": 6, "bottom": 6, "left": 8, "right": 8}]
            }
        },
        "page": {
            "*": {"background": [{"color": {"solid": {"color": "#F1F5F9"}}, "transparency": 0}]}
        },
        "card": {
            "*": {
                "labels": [{"color": {"solid": {"color": "#0F2942"}}, "fontSize": 20, "fontFamily": "Segoe UI Semibold"}],
                "categoryLabels": [{"show": False}],
                "padding": [{"top": 5, "bottom": 4, "left": 10, "right": 10}]
            }
        },
        "slicer": {
            "*": {
                "header": [{"fontColor": {"solid": {"color": "#475569"}}, "textSize": 8.5, "fontFamily": "Segoe UI Semibold"}],
                "items": [{"fontColor": {"solid": {"color": "#0F172A"}}, "textSize": 8.5, "padding": 2}],
                "padding": [{"top": 4, "bottom": 6, "left": 8, "right": 8}]
            }
        },
        "tableEx": {
            "*": {
                "columnHeaders": [{"fontColor": {"solid": {"color": "#FFFFFF"}}, "backColor": {"solid": {"color": "#0F2942"}}, "fontSize": 8.5}],
                "values": [{"fontColorPrimary": {"solid": {"color": "#1E293B"}}, "backColorPrimary": {"solid": {"color": "#FFFFFF"}}, "backColorSecondary": {"solid": {"color": "#F8FAFC"}}, "fontSize": 8.5}],
                "grid": [{"gridHorizontal": True, "gridHorizontalColor": {"solid": {"color": "#E2E8F0"}}, "outlineColor": {"solid": {"color": "#CBD5E1"}}}]
            }
        },
        "pivotTable": {
            "*": {
                "columnHeaders": [{"fontColor": {"solid": {"color": "#FFFFFF"}}, "backColor": {"solid": {"color": "#0F2942"}}, "fontSize": 8.5}],
                "rowHeaders": [{"fontColor": {"solid": {"color": "#0F2942"}}, "backColor": {"solid": {"color": "#F8FAFC"}}, "fontSize": 8.5}],
                "values": [{"fontColorPrimary": {"solid": {"color": "#1E293B"}}, "fontSize": 8.5}]
            }
        }
    }
}
write_json(os.path.join(BASE_DIR, "RoadSafetyTheme_v2.json"), THEME)
write_json(os.path.join(RPT_DIR, "StaticResources", "RegisteredResources", "RoadSafetyTheme_v2.json"), THEME)

# ---------------------------------------------------------------------------
# 2. Root .pbip & .gitignore
# ---------------------------------------------------------------------------
write_json(os.path.join(BASE_DIR, f"{PROJECT_NAME}.pbip"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
    "version": "1.0",
    "artifacts": [{"report": {"path": f"{PROJECT_NAME}.Report"}}],
    "settings": {"enableAutoRecovery": True}
})
write_text(os.path.join(BASE_DIR, ".gitignore"), """**/.pbi/localSettings.json
**/.pbi/cache.abf
**/.pbi/unappliedChanges.json
*.pbix
*.pbit
""")

# ---------------------------------------------------------------------------
# 3. Semantic Model (Star Schema + Dim_City + Engineered Fields + 35 Measures)
# ---------------------------------------------------------------------------
write_json(os.path.join(SM_DIR, ".platform"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
    "metadata": {"type": "SemanticModel", "displayName": PROJECT_NAME},
    "config": {"version": "2.0", "logicalId": uid("sm-id")}
})
write_json(os.path.join(SM_DIR, "definition.pbism"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
    "version": "4.2",
    "settings": {}
})
write_text(os.path.join(SM_DIR, "definition", "database.tmdl"), "database\n\tcompatibilityLevel: 1567\n")
write_text(os.path.join(SM_DIR, "definition", "model.tmdl"), """model Model
\tculture: en-US
\tdefaultPowerBIDataSourceVersion: powerBI_V3
\tsourceQueryCulture: en-IN
\tdataAccessOptions
\t\tlegacyRedirects
\t\treturnErrorValuesAsNull

annotation PBI_QueryOrder = ["DataFilePath","Fact_Accidents"]

annotation __PBI_TimeIntelligenceEnabled = 0

ref table Fact_Accidents
ref table Dim_City
ref table Dim_Date
ref table Dim_Hour
ref table _Measures

ref cultureInfo en-US
""")
write_text(os.path.join(SM_DIR, "definition", "cultures", "en-US.tmdl"), """cultureInfo en-US
\tlinguisticMetadata = {"Version":"1.0.0","Language":"en-US"}
\t\tcontentType: json
""")
write_text(
    os.path.join(SM_DIR, "definition", "expressions.tmdl"),
    f'expression DataFilePath = "{CSV_DEFAULT_PATH}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]\n\tlineageTag: {uid("expr-dfp")}\n'
)

# Fact_Accidents.tmdl with NEW engineered columns!
fact_tmdl = f"""table Fact_Accidents
\tlineageTag: {uid("tbl-fact")}

\tcolumn 'Accident ID'
\t\tdataType: string
\t\tlineageTag: {uid("fc-id")}
\t\tsummarizeBy: none
\t\tsourceColumn: Accident ID

\tcolumn Date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tlineageTag: {uid("fc-date")}
\t\tsummarizeBy: none
\t\tsourceColumn: Date

\t\tannotation UnderlyingDateTimeDataType = Date

\tcolumn Time
\t\tdataType: string
\t\tlineageTag: {uid("fc-time")}
\t\tsummarizeBy: none
\t\tsourceColumn: Time

\tcolumn Hour
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {uid("fc-hour")}
\t\tsummarizeBy: none
\t\tsourceColumn: Hour

\tcolumn City
\t\tdataType: string
\t\tdataCategory: City
\t\tlineageTag: {uid("fc-city")}
\t\tsummarizeBy: none
\t\tsourceColumn: City

\tcolumn 'Road Type'
\t\tdataType: string
\t\tlineageTag: {uid("fc-road")}
\t\tsummarizeBy: none
\t\tsourceColumn: Road Type

\tcolumn 'Junction Type'
\t\tdataType: string
\t\tlineageTag: {uid("fc-junc")}
\t\tsummarizeBy: none
\t\tsourceColumn: Junction Type

\tcolumn Weather
\t\tdataType: string
\t\tlineageTag: {uid("fc-weather")}
\t\tsummarizeBy: none
\t\tsourceColumn: Weather

\tcolumn 'Traffic Congestion'
\t\tdataType: string
\t\tlineageTag: {uid("fc-cong")}
\t\tsummarizeBy: none
\t\tsourceColumn: Traffic Congestion

\tcolumn Cause
\t\tdataType: string
\t\tlineageTag: {uid("fc-cause")}
\t\tsummarizeBy: none
\t\tsourceColumn: Cause

\tcolumn 'Road User'
\t\tdataType: string
\t\tlineageTag: {uid("fc-user")}
\t\tsummarizeBy: none
\t\tsourceColumn: Road User

\tcolumn Severity
\t\tdataType: string
\t\tlineageTag: {uid("fc-sev")}
\t\tsummarizeBy: none
\t\tsourceColumn: Severity
\t\tsortByColumn: 'Severity Order'

\tcolumn Killed
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {uid("fc-killed")}
\t\tsummarizeBy: sum
\t\tsourceColumn: Killed

\tcolumn Injured
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {uid("fc-injured")}
\t\tsummarizeBy: sum
\t\tsourceColumn: Injured

\tcolumn Casualties = Fact_Accidents[Killed] + Fact_Accidents[Injured]
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {uid("fc-cas")}
\t\tsummarizeBy: sum

\tcolumn 'Severity Order'
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("fc-sevord")}
\t\tsummarizeBy: none
\t\tsourceColumn: Severity Order

\tcolumn 'Accident Outcome' =
\t\t\tSWITCH(
\t\t\t    TRUE(),
\t\t\t    Fact_Accidents[Killed] > 0 && Fact_Accidents[Injured] > 0, "Fatal + Injury",
\t\t\t    Fact_Accidents[Killed] > 0, "Fatal Only",
\t\t\t    Fact_Accidents[Injured] > 0, "Injury Only",
\t\t\t    "No Injury"
\t\t\t)
\t\tdataType: string
\t\tlineageTag: {uid("fc-outcome")}
\t\tsummarizeBy: none

\tcolumn 'Fatality Group' =
\t\t\tSWITCH(
\t\t\t    TRUE(),
\t\t\t    Fact_Accidents[Killed] >= 2, "Multi-Fatal (2+)",
\t\t\t    Fact_Accidents[Killed] = 1, "Single Fatal (1)",
\t\t\t    "Non-Fatal (0)"
\t\t\t)
\t\tdataType: string
\t\tlineageTag: {uid("fc-fatgrp")}
\t\tsummarizeBy: none

\tcolumn 'Casualty Group' =
\t\t\tSWITCH(
\t\t\t    TRUE(),
\t\t\t    Fact_Accidents[Casualties] >= 5, "Mass Casualty (5+)",
\t\t\t    Fact_Accidents[Casualties] >= 2, "Multiple (2-4)",
\t\t\t    Fact_Accidents[Casualties] = 1, "Single (1)",
\t\t\t    "None (0)"
\t\t\t)
\t\tdataType: string
\t\tlineageTag: {uid("fc-casgrp")}
\t\tsummarizeBy: none
\t\tsortByColumn: 'Casualty Group Sort'

\tcolumn 'Casualty Group Sort' =
\t\t\tSWITCH(
\t\t\t    TRUE(),
\t\t\t    Fact_Accidents[Casualties] = 0, 1,
\t\t\t    Fact_Accidents[Casualties] = 1, 2,
\t\t\t    Fact_Accidents[Casualties] <= 4, 3,
\t\t\t    4
\t\t\t)
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("fc-casgrpsort")}
\t\tsummarizeBy: none

\tcolumn 'Risk Score' = Fact_Accidents[Killed] * 10 + Fact_Accidents[Injured] * 2
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {uid("fc-riskscore")}
\t\tsummarizeBy: sum

\tpartition Fact_Accidents = m
\t\tmode: import
\t\tsource =
""" + """\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFilePath), [Delimiter=",", Columns=14, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {{"Accident ID", type text}, {"Date", type date}, {"Time", type text}, {"Hour", Int64.Type}, {"City", type text}, {"Road Type", type text}, {"Junction Type", type text}, {"Weather", type text}, {"Traffic Congestion", type text}, {"Cause", type text}, {"Road User", type text}, {"Severity", type text}, {"Killed", Int64.Type}, {"Injured", Int64.Type}}, "en-US"),
\t\t\t    TrimmedText = Table.TransformColumns(ChangedTypes, {{"City", Text.Trim, type text}, {"Road Type", Text.Trim, type text}, {"Junction Type", Text.Trim, type text}, {"Weather", Text.Trim, type text}, {"Traffic Congestion", Text.Trim, type text}, {"Cause", Text.Trim, type text}, {"Road User", Text.Trim, type text}, {"Severity", Text.Trim, type text}}),
\t\t\t    AddSeverityOrder = Table.AddColumn(TrimmedText, "Severity Order", each if [Severity] = "Fatal" then 1 else if [Severity] = "Injury" then 2 else if [Severity] = "No Injury" then 3 else 4, Int64.Type)
\t\t\tin
\t\t\t    AddSeverityOrder
"""
write_text(os.path.join(SM_DIR, "definition", "tables", "Fact_Accidents.tmdl"), fact_tmdl)

# Dim_City.tmdl (All 50 Indian cities mapped to State, Region, Tier, Safety Tier, Lat/Lon!)
city_rows = []
for c in sorted(CITY_META.keys()):
    st, reg, tier, lat, lon = CITY_META[c]
    stier = safety_tier(c)
    city_rows.append(f'\t\t\t    {{"{c}", "{st}", "{reg}", "{tier}", "{stier}", "India", {lat}, {lon}}}')
city_datatable = ",\n".join(city_rows)

dim_city_tmdl = f"""table Dim_City
\tlineageTag: {uid("tbl-city")}

\tcolumn City
\t\tdataType: string
\t\tisKey
\t\tdataCategory: City
\t\tlineageTag: {uid("dc-city")}
\t\tsummarizeBy: none
\t\tsourceColumn: [City]

\tcolumn State
\t\tdataType: string
\t\tdataCategory: StateOrProvince
\t\tlineageTag: {uid("dc-state")}
\t\tsummarizeBy: none
\t\tsourceColumn: [State]

\tcolumn Region
\t\tdataType: string
\t\tlineageTag: {uid("dc-region")}
\t\tsummarizeBy: none
\t\tsourceColumn: [Region]

\tcolumn 'City Tier'
\t\tdataType: string
\t\tlineageTag: {uid("dc-tier")}
\t\tsummarizeBy: none
\t\tsourceColumn: [City Tier]

\tcolumn 'City Safety Tier'
\t\tdataType: string
\t\tlineageTag: {uid("dc-stier")}
\t\tsummarizeBy: none
\t\tsourceColumn: [City Safety Tier]

\tcolumn Country
\t\tdataType: string
\t\tdataCategory: Country
\t\tlineageTag: {uid("dc-country")}
\t\tsummarizeBy: none
\t\tsourceColumn: [Country]

\tcolumn Latitude
\t\tdataType: double
\t\tdataCategory: Latitude
\t\tlineageTag: {uid("dc-lat")}
\t\tsummarizeBy: average
\t\tsourceColumn: [Latitude]

\tcolumn Longitude
\t\tdataType: double
\t\tdataCategory: Longitude
\t\tlineageTag: {uid("dc-lon")}
\t\tsummarizeBy: average
\t\tsourceColumn: [Longitude]

\tpartition Dim_City = calculated
\t\tmode: import
\t\tsource =
\t\t\tDATATABLE(
\t\t\t    "City", STRING,
\t\t\t    "State", STRING,
\t\t\t    "Region", STRING,
\t\t\t    "City Tier", STRING,
\t\t\t    "City Safety Tier", STRING,
\t\t\t    "Country", STRING,
\t\t\t    "Latitude", DOUBLE,
\t\t\t    "Longitude", DOUBLE,
\t\t\t    {{
{city_datatable}
\t\t\t    }}
\t\t\t)
"""
# Fix python f-string double braces around DATATABLE row list
dim_city_tmdl = dim_city_tmdl.replace("{{\n", "{\n").replace("\n\t\t\t    }}", "\n\t\t\t    }")
write_text(os.path.join(SM_DIR, "definition", "tables", "Dim_City.tmdl"), dim_city_tmdl)

# Dim_Date.tmdl (Adds Indian Season!)
dim_date_tmdl = f"""table Dim_Date
\tlineageTag: {uid("tbl-date")}
\tdataCategory: Time

\tcolumn Date
\t\tdataType: dateTime
\t\tisKey
\t\tformatString: Short Date
\t\tlineageTag: {uid("dd-date")}
\t\tsummarizeBy: none
\t\tsourceColumn: [Date]

\t\tannotation UnderlyingDateTimeDataType = Date

\tcolumn Year = YEAR(Dim_Date[Date])
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {uid("dd-year")}
\t\tsummarizeBy: none

\tcolumn Quarter = "Q" & QUARTER(Dim_Date[Date])
\t\tdataType: string
\t\tlineageTag: {uid("dd-qtr")}
\t\tsummarizeBy: none

\tcolumn MonthNum = MONTH(Dim_Date[Date])
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("dd-mnum")}
\t\tsummarizeBy: none

\tcolumn MonthName = FORMAT(Dim_Date[Date], "MMM")
\t\tdataType: string
\t\tlineageTag: {uid("dd-mname")}
\t\tsummarizeBy: none
\t\tsortByColumn: MonthNum

\tcolumn MonthYear = FORMAT(Dim_Date[Date], "MMM YYYY")
\t\tdataType: string
\t\tlineageTag: {uid("dd-my")}
\t\tsummarizeBy: none
\t\tsortByColumn: MonthYearSort

\tcolumn MonthYearSort = YEAR(Dim_Date[Date]) * 100 + MONTH(Dim_Date[Date])
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("dd-mysort")}
\t\tsummarizeBy: none

\tcolumn DayOfWeekNum = WEEKDAY(Dim_Date[Date], 2)
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("dd-downum")}
\t\tsummarizeBy: none

\tcolumn DayName = FORMAT(Dim_Date[Date], "ddd")
\t\tdataType: string
\t\tlineageTag: {uid("dd-dname")}
\t\tsummarizeBy: none
\t\tsortByColumn: DayOfWeekNum

\tcolumn DayType = IF(WEEKDAY(Dim_Date[Date], 2) >= 6, "Weekend", "Weekday")
\t\tdataType: string
\t\tlineageTag: {uid("dd-dtype")}
\t\tsummarizeBy: none

\tcolumn Season =
\t\t\tSWITCH(
\t\t\t    MONTH(Dim_Date[Date]),
\t\t\t    12, "Winter (Dec-Feb)", 1, "Winter (Dec-Feb)", 2, "Winter (Dec-Feb)",
\t\t\t    3, "Summer (Mar-May)", 4, "Summer (Mar-May)", 5, "Summer (Mar-May)",
\t\t\t    6, "Monsoon (Jun-Sep)", 7, "Monsoon (Jun-Sep)", 8, "Monsoon (Jun-Sep)", 9, "Monsoon (Jun-Sep)",
\t\t\t    "Post-Monsoon (Oct-Nov)"
\t\t\t)
\t\tdataType: string
\t\tlineageTag: {uid("dd-season")}
\t\tsummarizeBy: none
\t\tsortByColumn: SeasonSort

\tcolumn SeasonSort =
\t\t\tSWITCH(
\t\t\t    MONTH(Dim_Date[Date]),
\t\t\t    12, 1, 1, 1, 2, 1,
\t\t\t    3, 2, 4, 2, 5, 2,
\t\t\t    6, 3, 7, 3, 8, 3, 9, 3,
\t\t\t    4
\t\t\t)
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("dd-seasonsort")}
\t\tsummarizeBy: none

\tpartition Dim_Date = calculated
\t\tmode: import
\t\tsource = CALENDAR(DATE(2023, 1, 1), DATE(2024, 12, 31))
"""
write_text(os.path.join(SM_DIR, "definition", "tables", "Dim_Date.tmdl"), dim_date_tmdl)

# Dim_Hour.tmdl (Adds DayNight!)
dim_hour_tmdl = f"""table Dim_Hour
\tlineageTag: {uid("tbl-hour")}

\tcolumn Hour
\t\tdataType: int64
\t\tisKey
\t\tformatString: 00
\t\tlineageTag: {uid("dh-hour")}
\t\tsummarizeBy: none
\t\tsourceColumn: [Value]

\tcolumn HourLabel = FORMAT(Dim_Hour[Hour], "00") & ":00"
\t\tdataType: string
\t\tlineageTag: {uid("dh-label")}
\t\tsummarizeBy: none
\t\tsortByColumn: Hour

\tcolumn TimeBand =
\t\t\tSWITCH(
\t\t\t    TRUE(),
\t\t\t    Dim_Hour[Hour] <= 5, "Night (00-05)",
\t\t\t    Dim_Hour[Hour] <= 9, "Morning Rush (06-09)",
\t\t\t    Dim_Hour[Hour] <= 15, "Midday (10-15)",
\t\t\t    Dim_Hour[Hour] <= 19, "Evening Rush (16-19)",
\t\t\t    "Late Evening (20-23)"
\t\t\t)
\t\tdataType: string
\t\tlineageTag: {uid("dh-band")}
\t\tsummarizeBy: none
\t\tsortByColumn: TimeBandSort

\tcolumn TimeBandSort =
\t\t\tSWITCH(
\t\t\t    TRUE(),
\t\t\t    Dim_Hour[Hour] <= 5, 1,
\t\t\t    Dim_Hour[Hour] <= 9, 2,
\t\t\t    Dim_Hour[Hour] <= 15, 3,
\t\t\t    Dim_Hour[Hour] <= 19, 4,
\t\t\t    5
\t\t\t)
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("dh-bandsort")}
\t\tsummarizeBy: none

\tcolumn DayNight = IF(Dim_Hour[Hour] >= 6 && Dim_Hour[Hour] <= 17, "Daytime (06-17h)", "Nighttime (18-05h)")
\t\tdataType: string
\t\tlineageTag: {uid("dh-dn")}
\t\tsummarizeBy: none

\tcolumn IsPeakHour = IF(Dim_Hour[Hour] IN {{17, 18, 19}}, "Peak (17-19h)", "Off-Peak")
\t\tdataType: string
\t\tlineageTag: {uid("dh-peak")}
\t\tsummarizeBy: none

\tpartition Dim_Hour = calculated
\t\tmode: import
\t\tsource = GENERATESERIES(0, 23, 1)
"""
write_text(os.path.join(SM_DIR, "definition", "tables", "Dim_Hour.tmdl"), dim_hour_tmdl)

# _Measures.tmdl (35+ rich DAX measures including Dynamic Executive Narrative!)
measures_tmdl = f"""table _Measures
\tlineageTag: {uid("tbl-meas")}

\tmeasure 'Total Accidents' = COUNTROWS(Fact_Accidents)
\t\tformatString: #,0
\t\tdisplayFolder: Core KPIs
\t\tlineageTag: {uid("m-tot")}

\tmeasure 'Fatal Accidents' = CALCULATE(COUNTROWS(Fact_Accidents), Fact_Accidents[Severity] = "Fatal")
\t\tformatString: #,0
\t\tdisplayFolder: Core KPIs
\t\tlineageTag: {uid("m-fat")}

\tmeasure 'Injury Accidents' = CALCULATE(COUNTROWS(Fact_Accidents), Fact_Accidents[Severity] = "Injury")
\t\tformatString: #,0
\t\tdisplayFolder: Core KPIs
\t\tlineageTag: {uid("m-inj-acc")}

\tmeasure 'No Injury Accidents' = CALCULATE(COUNTROWS(Fact_Accidents), Fact_Accidents[Severity] = "No Injury")
\t\tformatString: #,0
\t\tdisplayFolder: Core KPIs
\t\tlineageTag: {uid("m-noinj")}

\tmeasure 'Total Killed' = SUM(Fact_Accidents[Killed])
\t\tformatString: #,0
\t\tdisplayFolder: Core KPIs
\t\tlineageTag: {uid("m-kill")}

\tmeasure 'Total Injured' = SUM(Fact_Accidents[Injured])
\t\tformatString: #,0
\t\tdisplayFolder: Core KPIs
\t\tlineageTag: {uid("m-inj")}

\tmeasure 'Total Casualties' = [Total Killed] + [Total Injured]
\t\tformatString: #,0
\t\tdisplayFolder: Core KPIs
\t\tlineageTag: {uid("m-cas")}

\tmeasure 'Multi-Fatal Accidents' = CALCULATE(COUNTROWS(Fact_Accidents), Fact_Accidents[Killed] >= 2)
\t\tformatString: #,0
\t\tdisplayFolder: Severe Incidents
\t\tlineageTag: {uid("m-multifat")}

\tmeasure 'Mass Casualty Accidents' = CALCULATE(COUNTROWS(Fact_Accidents), Fact_Accidents[Casualties] >= 5)
\t\tformatString: #,0
\t\tdisplayFolder: Severe Incidents
\t\tlineageTag: {uid("m-masscas")}

\tmeasure 'Total Risk Score' = SUM(Fact_Accidents[Risk Score])
\t\tformatString: #,0
\t\tdisplayFolder: Severe Incidents
\t\tlineageTag: {uid("m-risktot")}

\tmeasure 'Avg Risk Index' = DIVIDE([Total Risk Score], [Total Accidents], 0)
\t\tformatString: 0.00
\t\tdisplayFolder: Severe Incidents
\t\tlineageTag: {uid("m-riskavg")}

\tmeasure 'Fatality Rate %' = DIVIDE([Fatal Accidents], [Total Accidents], 0)
\t\tformatString: 0.0%
\t\tdisplayFolder: Rates & Ratios
\t\tlineageTag: {uid("m-fatrate")}

\tmeasure 'India Avg Fatality Rate %' = CALCULATE([Fatality Rate %], ALL(Dim_City), ALL(Fact_Accidents[City]))
\t\tformatString: 0.0%
\t\tdisplayFolder: Rates & Ratios
\t\tlineageTag: {uid("m-indavg")}

\tmeasure 'Fatality Index vs India' = DIVIDE([Fatality Rate %], [India Avg Fatality Rate %], 0)
\t\tformatString: 0.00"x"
\t\tdisplayFolder: Rates & Ratios
\t\tlineageTag: {uid("m-fatidx")}

\tmeasure 'Injury Rate %' = DIVIDE([Injury Accidents], [Total Accidents], 0)
\t\tformatString: 0.0%
\t\tdisplayFolder: Rates & Ratios
\t\tlineageTag: {uid("m-injrate")}

\tmeasure 'Killed per Fatal Accident' = DIVIDE([Total Killed], [Fatal Accidents], 0)
\t\tformatString: 0.00
\t\tdisplayFolder: Rates & Ratios
\t\tlineageTag: {uid("m-kpf")}

\tmeasure 'Casualties per Accident' = DIVIDE([Total Casualties], [Total Accidents], 0)
\t\tformatString: 0.00
\t\tdisplayFolder: Rates & Ratios
\t\tlineageTag: {uid("m-cpa")}

\tmeasure 'Killed per 100 Accidents' = DIVIDE([Total Killed] * 100, [Total Accidents], 0)
\t\tformatString: 0.0
\t\tdisplayFolder: Rates & Ratios
\t\tlineageTag: {uid("m-k100")}

\tmeasure 'Cities Covered' = DISTINCTCOUNT(Fact_Accidents[City])
\t\tformatString: #,0
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-cities")}

\tmeasure 'States Covered' = DISTINCTCOUNT(Dim_City[State])
\t\tformatString: #,0
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-states")}

\tmeasure 'Regions Covered' = DISTINCTCOUNT(Dim_City[Region])
\t\tformatString: #,0
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-regions")}

\tmeasure 'Avg Daily Accidents' = DIVIDE([Total Accidents], DISTINCTCOUNT(Fact_Accidents[Date]), 0)
\t\tformatString: #,0.0
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-avgday")}

\tmeasure 'Evening Rush Share %' = DIVIDE(CALCULATE([Total Accidents], Dim_Hour[Hour] IN {{17, 18, 19}}), [Total Accidents], 0)
\t\tformatString: 0.0%
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-eve")}

\tmeasure 'Nighttime Share %' = DIVIDE(CALCULATE([Total Accidents], Dim_Hour[DayNight] = "Nighttime (18-05h)"), [Total Accidents], 0)
\t\tformatString: 0.0%
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-night")}

\tmeasure 'Weekend Accidents' = CALCULATE([Total Accidents], Dim_Date[DayType] = "Weekend")
\t\tformatString: #,0
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-wknd")}

\tmeasure 'Peak Hour Label' =
\t\t\tVAR TopHr = TOPN(1, ALLSELECTED(Dim_Hour[HourLabel]), [Total Accidents], DESC)
\t\t\tRETURN CONCATENATEX(TopHr, Dim_Hour[HourLabel], ", ")
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-pk")}

\tmeasure 'Top City' =
\t\t\tVAR TopC = TOPN(1, ALLSELECTED(Dim_City[City]), [Total Accidents], DESC)
\t\t\tRETURN CONCATENATEX(TopC, Dim_City[City], ", ")
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-topcity")}

\tmeasure 'Most Lethal City' =
\t\t\tVAR TopL = TOPN(1, ALLSELECTED(Dim_City[City]), [Fatality Rate %], DESC)
\t\t\tRETURN CONCATENATEX(TopL, Dim_City[City], ", ")
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-lethcity")}

\tmeasure 'Highest Risk Region' =
\t\t\tVAR TopR = TOPN(1, ALLSELECTED(Dim_City[Region]), [Fatality Rate %], DESC)
\t\t\tRETURN CONCATENATEX(TopR, Dim_City[Region], ", ")
\t\tdisplayFolder: Geography & Time
\t\tlineageTag: {uid("m-topreg")}

\tmeasure 'Over-speeding Share %' = DIVIDE(CALCULATE([Total Accidents], Fact_Accidents[Cause] = "Over-speeding"), [Total Accidents], 0)
\t\tformatString: 0.0%
\t\tdisplayFolder: Risk & Users
\t\tlineageTag: {uid("m-os")}

\tmeasure 'Two-Wheeler Share %' = DIVIDE(CALCULATE([Total Accidents], Fact_Accidents[Road User] = "Two-Wheelers"), [Total Accidents], 0)
\t\tformatString: 0.0%
\t\tdisplayFolder: Risk & Users
\t\tlineageTag: {uid("m-tw")}

\tmeasure 'Pedestrian Share %' = DIVIDE(CALCULATE([Total Accidents], Fact_Accidents[Road User] = "Pedestrians"), [Total Accidents], 0)
\t\tformatString: 0.0%
\t\tdisplayFolder: Risk & Users
\t\tlineageTag: {uid("m-ped")}

\tmeasure 'Accidents YoY %' =
\t\t\tVAR CurrVal = [Total Accidents]
\t\t\tVAR PrevVal = CALCULATE([Total Accidents], SAMEPERIODLASTYEAR(Dim_Date[Date]))
\t\t\tRETURN IF(NOT ISBLANK(PrevVal) && PrevVal > 0, DIVIDE(CurrVal - PrevVal, PrevVal))
\t\tformatString: +0.0%;-0.0%;0.0%
\t\tdisplayFolder: Time Intelligence
\t\tlineageTag: {uid("m-yoy")}

\tmeasure 'Dynamic Executive Insight' =
\t\t\tVAR _Acc = FORMAT([Total Accidents], "#,0")
\t\t\tVAR _Kill = FORMAT([Total Killed], "#,0")
\t\t\tVAR _Rate = FORMAT([Fatality Rate %], "0.0%")
\t\t\tVAR _City = [Top City]
\t\t\tVAR _Lethal = [Most Lethal City]
\t\t\tVAR _Peak = [Peak Hour Label]
\t\t\tVAR _OS = FORMAT([Over-speeding Share %], "0.0%")
\t\t\tVAR _TW = FORMAT([Two-Wheeler Share %], "0.0%")
\t\t\tRETURN
\t\t\t    "Current selection: " & _Acc & " accidents & " & _Kill & " deaths (" & _Rate & " fatal rate). " &
\t\t\t    "Highest volume: " & _City & "  |  Most lethal: " & _Lethal & "  |  Peak hour: " & _Peak & ". " &
\t\t\t    "Over-speeding drives " & _OS & " of incidents; Two-Wheelers represent " & _TW & "."
\t\tdisplayFolder: Dynamic Narratives
\t\tlineageTag: {uid("m-insight")}

\tmeasure 'Fatality Color' =
\t\t\tSWITCH(
\t\t\t    TRUE(),
\t\t\t    [Fatality Rate %] >= 0.40, "#C0392B",
\t\t\t    [Fatality Rate %] >= 0.20, "#D97706",
\t\t\t    "#0D9488"
\t\t\t)
\t\tdisplayFolder: Dynamic Narratives
\t\tlineageTag: {uid("m-fatcol")}

\tcolumn Hidden
\t\tdataType: int64
\t\tisHidden
\t\tlineageTag: {uid("m-hidden")}
\t\tsummarizeBy: none
\t\tsourceColumn: [Hidden]

\tpartition _Measures = calculated
\t\tmode: import
\t\tsource = ROW("Hidden", 1)
"""
write_text(os.path.join(SM_DIR, "definition", "tables", "_Measures.tmdl"), measures_tmdl)

# relationships.tmdl (3-dim Star Schema!)
write_text(os.path.join(SM_DIR, "definition", "relationships.tmdl"), f"""relationship {uid("rel-date")}
\tfromColumn: Fact_Accidents.Date
\ttoColumn: Dim_Date.Date

relationship {uid("rel-hour")}
\tfromColumn: Fact_Accidents.Hour
\ttoColumn: Dim_Hour.Hour

relationship {uid("rel-city")}
\tfromColumn: Fact_Accidents.City
\ttoColumn: Dim_City.City
""")

# ---------------------------------------------------------------------------
# 4. Report (PBIR Format — 6 Polished Pages, Exact Colors Baked In!)
# ---------------------------------------------------------------------------
SCHEMA_VC = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.0.0/schema.json"

write_json(os.path.join(RPT_DIR, ".platform"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
    "metadata": {"type": "Report", "displayName": PROJECT_NAME},
    "config": {"version": "2.0", "logicalId": uid("rpt-id")}
})
write_json(os.path.join(RPT_DIR, "definition.pbir"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
    "version": "4.0",
    "datasetReference": {"byPath": {"path": f"../{PROJECT_NAME}.SemanticModel"}}
})
write_json(os.path.join(RPT_DIR, "definition", "version.json"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json",
    "version": "2.0.0"
})
write_json(os.path.join(RPT_DIR, "definition", "report.json"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/3.0.0/schema.json",
    "themeCollection": {
        "baseTheme": {
            "name": "CY24SU10",
            "reportVersionAtImport": {"visual": "2.0.0", "report": "3.0.0", "page": "2.0.0"},
            "type": "SharedResources"
        },
        "customTheme": {
            "name": "RoadSafetyTheme_v2.json",
            "reportVersionAtImport": {"visual": "2.0.0", "report": "3.0.0", "page": "2.0.0"},
            "type": "RegisteredResources"
        }
    },
    "resourcePackages": [
        {
            "name": "RegisteredResources",
            "type": "RegisteredResources",
            "items": [{"name": "RoadSafetyTheme_v2.json", "path": "RoadSafetyTheme_v2.json", "type": "CustomTheme"}]
        }
    ],
    "settings": {
        "useStylableVisualContainerHeader": True,
        "exportDataMode": "AllowSummarized",
        "defaultDrillFilterOtherVisuals": True
    }
})

# Helper builders
def col_ref(entity, prop, active=None):
    p = {"field": {"Column": {"Expression": {"SourceRef": {"Entity": entity}}, "Property": prop}}, "queryRef": f"{entity}.{prop}"}
    if active is not None:
        p["active"] = active
    return p

def meas_ref(entity, prop):
    return {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": entity}}, "Property": prop}}, "queryRef": f"{entity}.{prop}"}

def col_expr(entity, prop):
    return {"Column": {"Expression": {"SourceRef": {"Entity": entity}}, "Property": prop}}

def meas_expr(entity, prop):
    return {"Measure": {"Expression": {"SourceRef": {"Entity": entity}}, "Property": prop}}

def lit_bool(v):
    return {"expr": {"Literal": {"Value": "true" if v else "false"}}}

def lit_str(v):
    return {"expr": {"Literal": {"Value": f"'{v}'"}}}

def lit_num(v):
    return {"expr": {"Literal": {"Value": f"{v}D"}}}

def lit_color(hex_c):
    return {"solid": {"color": {"expr": {"Literal": {"Value": f"'{hex_c}'"}}}}}

def title_obj(text, font_size=10.5, color="#0F2942"):
    return {"title": [{"properties": {"show": lit_bool(True), "text": lit_str(text), "fontSize": lit_num(font_size), "fontColor": lit_color(color)}}]}

# Exact categorical color selectors for Severity (Red/Amber/Slate baked right in!)
def severity_color_objects():
    pairs = [("Fatal", "#C0392B"), ("Injury", "#D97706"), ("No Injury", "#64748B")]
    return [
        {
            "selector": {
                "data": [{
                    "scopeId": {
                        "Comparison": {
                            "ComparisonKind": 0,
                            "Left": {"Column": {"Expression": {"SourceRef": {"Entity": "Fact_Accidents"}}, "Property": "Severity"}},
                            "Right": {"Literal": {"Value": f"'{val}'"}}
                        }
                    }
                }]
            },
            "properties": {"fill": lit_color(hex_c)}
        }
        for val, hex_c in pairs
    ]

def make_header(pid, title, subtitle):
    name = vid(f"{pid}-hdr")
    return name, {
        "$schema": SCHEMA_VC,
        "name": name,
        "position": {"x": 0, "y": 0, "z": 100, "width": 1280, "height": 62, "tabOrder": 0},
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [{"properties": {"paragraphs": [
                    {"textRuns": [{"value": title, "textStyle": {"fontFamily": "Segoe UI Semibold", "fontSize": "17px", "color": "#FFFFFF"}}], "horizontalTextAlignment": "left"},
                    {"textRuns": [{"value": subtitle, "textStyle": {"fontFamily": "Segoe UI", "fontSize": "9.5px", "color": "#CBD5E1"}}], "horizontalTextAlignment": "left"}
                ]}}]
            },
            "visualContainerObjects": {
                "background": [{"properties": {"show": lit_bool(True), "color": lit_color("#0F2942")}}],
                "border": [{"properties": {"show": lit_bool(False)}}],
                "title": [{"properties": {"show": lit_bool(False)}}],
                "dropShadow": [{"properties": {"show": lit_bool(False)}}],
                "padding": [{"properties": {"top": lit_num(7), "left": lit_num(18), "bottom": lit_num(5), "right": lit_num(18)}}]
            }
        }
    }

def make_slicer(pid, key, entity, prop, x, y, w, h, z, label):
    name = vid(f"{pid}-sl-{key}")
    return name, {
        "$schema": SCHEMA_VC,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h, "tabOrder": z},
        "visual": {
            "visualType": "slicer",
            "query": {"queryState": {"Values": {"projections": [col_ref(entity, prop, True)]}}},
            "objects": {
                "data": [{"properties": {"mode": lit_str("Dropdown")}}],
                "header": [{"properties": {"show": lit_bool(True), "text": lit_str(label), "textSize": lit_num(8.5)}}],
                "items": [{"properties": {"textSize": lit_num(8.5)}}]
            },
            "visualContainerObjects": {
                "title": [{"properties": {"show": lit_bool(False)}}],
                "padding": [{"properties": {"top": lit_num(3), "bottom": lit_num(5), "left": lit_num(8), "right": lit_num(8)}}]
            }
        }
    }

def make_card(pid, key, entity, measure, x, y, w, h, z, label, accent_hex="#0F2942", font_size=20):
    name = vid(f"{pid}-cd-{key}")
    return name, {
        "$schema": SCHEMA_VC,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h, "tabOrder": z},
        "visual": {
            "visualType": "card",
            "query": {"queryState": {"Values": {"projections": [meas_ref(entity, measure)]}}},
            "objects": {
                "labels": [{"properties": {"color": lit_color(accent_hex), "fontSize": lit_num(font_size)}}],
                "categoryLabels": [{"properties": {"show": lit_bool(False)}}]
            },
            "visualContainerObjects": {
                **title_obj(label, 8.5, "#64748B"),
                "padding": [{"properties": {"top": lit_num(4), "bottom": lit_num(4), "left": lit_num(10), "right": lit_num(10)}}]
            }
        }
    }

def make_chart(pid, key, vtype, title_text, query_state, x, y, w, h, z,
               sort_field=None, sort_dir="Descending", objects=None, show_labels=False):
    name = vid(f"{pid}-ch-{key}")
    query = {"queryState": query_state}
    if sort_field is not None:
        query["sortDefinition"] = {"sort": [{"field": sort_field, "direction": sort_dir}]}
    vis_obj = {"visualType": vtype, "query": query, "visualContainerObjects": {**title_obj(title_text)}}
    objs = dict(objects) if objects else {}
    if show_labels:
        objs["labels"] = [{"properties": {"show": lit_bool(True), "fontSize": lit_num(8.5)}}]
    if objs:
        vis_obj["objects"] = objs
    return name, {
        "$schema": SCHEMA_VC,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "width": w, "height": h, "tabOrder": z},
        "visual": vis_obj
    }

# ---------------------------------------------------------------------------
# BUILD 6 PAGES (1280 × 720, zero clipping, zero overlaps!)
# Slicers: y=70, h=60 (8px taller than v1 -> crisp unclipped dropdowns!)
# KPIs:    y=138, h=74 (duplicate bottom label OFF, fontSize=20 -> spotless!)
# Body:    y=220..708 (total height 488px)
# ---------------------------------------------------------------------------
pages_spec = []

# PAGE 1: Executive Overview
p1 = "p1_exec_overview"
pages_spec.append((p1, "Executive Overview", [
    make_header(p1, "INDIA ROAD ACCIDENTS ANALYTICS v2  |  EXECUTIVE OVERVIEW",
                "163,271 Accidents  •  50 Cities  •  19 States/UTs  •  5 Regions  •  2023–2024"),
    make_slicer(p1, "yr", "Dim_Date", "Year", 16, 70, 303, 60, 200, "Year"),
    make_slicer(p1, "reg", "Dim_City", "Region", 331, 70, 303, 60, 201, "Region"),
    make_slicer(p1, "sev", "Fact_Accidents", "Severity", 646, 70, 303, 60, 202, "Severity"),
    make_slicer(p1, "road", "Fact_Accidents", "Road Type", 961, 70, 303, 60, 203, "Road Type"),

    make_card(p1, "tot", "_Measures", "Total Accidents", 16, 138, 240, 74, 300, "TOTAL ACCIDENTS", "#0F2942"),
    make_card(p1, "fat", "_Measures", "Fatal Accidents", 268, 138, 240, 74, 301, "FATAL ACCIDENTS", "#C0392B"),
    make_card(p1, "kill", "_Measures", "Total Killed", 520, 138, 240, 74, 302, "TOTAL KILLED", "#991B1B"),
    make_card(p1, "inj", "_Measures", "Total Injured", 772, 138, 240, 74, 303, "TOTAL INJURED", "#D97706"),
    make_card(p1, "rate", "_Measures", "Fatality Rate %", 1024, 138, 240, 74, 304, "FATALITY RATE %", "#0D9488"),

    make_chart(p1, "monthly", "lineChart", "Monthly Accident Trend (2023–2024)", {
        "Category": {"projections": [col_ref("Dim_Date", "MonthYear", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 16, 222, 796, 236, 400, sort_field=col_expr("Dim_Date", "MonthYear"), sort_dir="Ascending"),

    make_chart(p1, "sev", "donutChart", "Accidents by Severity", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Severity", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 824, 222, 440, 236, 401, objects={"dataPoint": severity_color_objects()}),

    make_chart(p1, "cause", "clusteredBarChart", "Accidents by Primary Cause", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Cause", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 16, 470, 440, 238, 402, sort_field=meas_expr("_Measures", "Total Accidents"), show_labels=True),

    make_chart(p1, "road", "clusteredBarChart", "Accidents by Road Type", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Road Type", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 468, 470, 396, 238, 403, sort_field=meas_expr("_Measures", "Total Accidents"), show_labels=True),

    make_chart(p1, "outcome", "clusteredBarChart", "Accident Outcome (New Field)", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Accident Outcome", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 876, 470, 388, 238, 404, sort_field=meas_expr("_Measures", "Total Accidents"), show_labels=True),
]))

# PAGE 2: India Map & Regional Intelligence
p2 = "p2_geo_map"
pages_spec.append((p2, "India Map & Regions", [
    make_header(p2, "GEOGRAPHIC INTELLIGENCE  |  INDIA MAP, REGIONS & STATES",
                "Compare Kerala (5–8% Fatal Rate) vs Punjab, Jharkhand, Bihar & UP (38–70% Fatal Rate)"),
    make_slicer(p2, "yr", "Dim_Date", "Year", 16, 70, 303, 60, 200, "Year"),
    make_slicer(p2, "reg", "Dim_City", "Region", 331, 70, 303, 60, 201, "Region"),
    make_slicer(p2, "sev", "Fact_Accidents", "Severity", 646, 70, 303, 60, 202, "Severity"),
    make_slicer(p2, "cause", "Fact_Accidents", "Cause", 961, 70, 303, 60, 203, "Cause"),

    make_card(p2, "regc", "_Measures", "Regions Covered", 16, 138, 303, 74, 300, "REGIONS COVERED", "#0F2942"),
    make_card(p2, "stc", "_Measures", "States Covered", 331, 138, 303, 74, 301, "STATES / UTs COVERED", "#2563EB"),
    make_card(p2, "cty", "_Measures", "Cities Covered", 646, 138, 303, 74, 302, "CITIES COVERED", "#0D9488"),
    make_card(p2, "hreg", "_Measures", "Highest Risk Region", 961, 138, 303, 74, 303, "HIGHEST FATALITY REGION", "#C0392B", font_size=18),

    make_chart(p2, "map", "map", "India City Map (Size = Total Killed, Color = Safety Tier)", {
        "Category": {"projections": [col_ref("Dim_City", "City", True)]},
        "Series": {"projections": [col_ref("Dim_City", "City Safety Tier")]},
        "Latitude": {"projections": [col_ref("Dim_City", "Latitude")]},
        "Longitude": {"projections": [col_ref("Dim_City", "Longitude")]},
        "Size": {"projections": [meas_ref("_Measures", "Total Killed")]}
    }, 16, 222, 600, 486, 400),

    make_chart(p2, "regcombo", "lineClusteredColumnComboChart", "Region Volume vs Fatality Rate %", {
        "Category": {"projections": [col_ref("Dim_City", "Region", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]},
        "Y2": {"projections": [meas_ref("_Measures", "Fatality Rate %")]}
    }, 628, 222, 636, 236, 401, sort_field=meas_expr("_Measures", "Total Accidents")),

    make_chart(p2, "staterate", "clusteredBarChart", "Fatality Rate % by State / UT", {
        "Category": {"projections": [col_ref("Dim_City", "State", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Fatality Rate %")]}
    }, 628, 470, 636, 238, 402, sort_field=meas_expr("_Measures", "Fatality Rate %"), show_labels=True),
]))

# PAGE 3: City Safety Scorecard
p3 = "p3_city_scorecard"
pages_spec.append((p3, "City Scorecard", [
    make_header(p3, "CITY SAFETY SCORECARD  |  VOLUME VS LETHALITY MATRIX",
                "Benchmarking All 50 Cities Against National Average (18.9% Fatal Rate  •  1.00x Index)"),
    make_slicer(p3, "reg", "Dim_City", "Region", 16, 70, 303, 60, 200, "Region"),
    make_slicer(p3, "st", "Dim_City", "State", 331, 70, 303, 60, 201, "State"),
    make_slicer(p3, "tier", "Dim_City", "City Safety Tier", 646, 70, 303, 60, 202, "Safety Tier"),
    make_slicer(p3, "yr", "Dim_Date", "Year", 961, 70, 303, 60, 203, "Year"),

    make_card(p3, "topc", "_Measures", "Top City", 16, 138, 303, 74, 300, "HIGHEST VOLUME CITY", "#0F2942", font_size=18),
    make_card(p3, "leth", "_Measures", "Most Lethal City", 331, 138, 303, 74, 301, "MOST LETHAL CITY", "#C0392B", font_size=18),
    make_card(p3, "mf", "_Measures", "Multi-Fatal Accidents", 646, 138, 303, 74, 302, "MULTI-FATAL (2+ KILLED)", "#991B1B"),
    make_card(p3, "cpa", "_Measures", "Casualties per Accident", 961, 138, 303, 74, 303, "CASUALTIES / ACCIDENT", "#D97706"),

    make_chart(p3, "lethbar", "clusteredBarChart", "Cities Ranked by Fatality Rate %", {
        "Category": {"projections": [col_ref("Dim_City", "City", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Fatality Rate %")]}
    }, 16, 222, 618, 236, 400, sort_field=meas_expr("_Measures", "Fatality Rate %")),

    make_chart(p3, "scatter", "scatterChart", "Risk Matrix: Volume vs Fatality Rate % (Bubble = Killed)", {
        "Category": {"projections": [col_ref("Dim_City", "City", True)]},
        "X": {"projections": [meas_ref("_Measures", "Total Accidents")]},
        "Y": {"projections": [meas_ref("_Measures", "Fatality Rate %")]},
        "Size": {"projections": [meas_ref("_Measures", "Total Killed")]}
    }, 646, 222, 618, 236, 401),

    make_chart(p3, "table", "tableEx", "Complete 50-City Safety Scorecard", {
        "Values": {"projections": [
            col_ref("Dim_City", "City"),
            col_ref("Dim_City", "State"),
            col_ref("Dim_City", "Region"),
            meas_ref("_Measures", "Total Accidents"),
            meas_ref("_Measures", "Fatal Accidents"),
            meas_ref("_Measures", "Fatality Rate %"),
            meas_ref("_Measures", "Fatality Index vs India"),
            meas_ref("_Measures", "Multi-Fatal Accidents"),
            meas_ref("_Measures", "Total Killed"),
            meas_ref("_Measures", "Total Injured"),
            meas_ref("_Measures", "Avg Risk Index")
        ]}
    }, 16, 470, 1248, 238, 402, sort_field=meas_expr("_Measures", "Total Accidents")),
]))

# PAGE 4: Time, Season & Day-Night
p4 = "p4_temporal_season"
pages_spec.append((p4, "Time & Seasons", [
    make_header(p4, "TEMPORAL, SEASONAL & DAY/NIGHT PATTERNS",
                "Evening Rush Peak (17:00–19:00 = 21.7%)  •  Indian Seasons  •  2023 vs 2024 YoY Comparison"),
    make_slicer(p4, "yr", "Dim_Date", "Year", 16, 70, 303, 60, 200, "Year"),
    make_slicer(p4, "reg", "Dim_City", "Region", 331, 70, 303, 60, 201, "Region"),
    make_slicer(p4, "road", "Fact_Accidents", "Road Type", 646, 70, 303, 60, 202, "Road Type"),
    make_slicer(p4, "cong", "Fact_Accidents", "Traffic Congestion", 961, 70, 303, 60, 203, "Traffic Congestion"),

    make_card(p4, "pk", "_Measures", "Peak Hour Label", 16, 138, 303, 74, 300, "PEAK ACCIDENT HOUR", "#C0392B"),
    make_card(p4, "eve", "_Measures", "Evening Rush Share %", 331, 138, 303, 74, 301, "EVENING RUSH (17–19H)", "#D97706"),
    make_card(p4, "ngt", "_Measures", "Nighttime Share %", 646, 138, 303, 74, 302, "NIGHTTIME (18–05H)", "#0F2942"),
    make_card(p4, "avg", "_Measures", "Avg Daily Accidents", 961, 138, 303, 74, 303, "AVG DAILY ACCIDENTS", "#0D9488"),

    make_chart(p4, "hrsev", "columnChart", "Accidents by Hour of Day & Severity", {
        "Category": {"projections": [col_ref("Dim_Hour", "HourLabel", True)]},
        "Series": {"projections": [col_ref("Fact_Accidents", "Severity")]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 16, 222, 760, 236, 400, sort_field=col_expr("Dim_Hour", "HourLabel"), sort_dir="Ascending",
       objects={"dataPoint": severity_color_objects()}),

    make_chart(p4, "season", "clusteredColumnChart", "Accidents by Indian Season (New Field)", {
        "Category": {"projections": [col_ref("Dim_Date", "Season", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 788, 222, 476, 236, 401, show_labels=True),

    make_chart(p4, "yoy", "lineChart", "YoY Monthly Trend (2023 vs 2024)", {
        "Category": {"projections": [col_ref("Dim_Date", "MonthName", True)]},
        "Series": {"projections": [col_ref("Dim_Date", "Year")]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 16, 470, 488, 238, 402),

    make_chart(p4, "dn", "donutChart", "Daytime vs Nighttime Split", {
        "Category": {"projections": [col_ref("Dim_Hour", "DayNight", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 516, 470, 260, 238, 403),

    make_chart(p4, "matrix", "pivotTable", "Day of Week × Time Band", {
        "Rows": {"projections": [col_ref("Dim_Date", "DayName", True)]},
        "Columns": {"projections": [col_ref("Dim_Hour", "TimeBand", True)]},
        "Values": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 788, 470, 476, 238, 404),
]))

# PAGE 5: Risk Factors & Road Users
p5 = "p5_risk_users"
pages_spec.append((p5, "Risk Factors & Users", [
    make_header(p5, "RISK FACTORS, CAUSES & VULNERABLE ROAD USERS",
                "Two-Wheelers & Pedestrians = 77.1%  •  Other NMT = 36.1% Fatal Rate  •  Over-speeding = 68.6%"),
    make_slicer(p5, "yr", "Dim_Date", "Year", 16, 70, 303, 60, 200, "Year"),
    make_slicer(p5, "reg", "Dim_City", "Region", 331, 70, 303, 60, 201, "Region"),
    make_slicer(p5, "sev", "Fact_Accidents", "Severity", 646, 70, 303, 60, 202, "Severity"),
    make_slicer(p5, "junc", "Fact_Accidents", "Junction Type", 961, 70, 303, 60, 203, "Junction Type"),

    make_card(p5, "os", "_Measures", "Over-speeding Share %", 16, 138, 303, 74, 300, "OVER-SPEEDING SHARE", "#C0392B"),
    make_card(p5, "tw", "_Measures", "Two-Wheeler Share %", 331, 138, 303, 74, 301, "TWO-WHEELER SHARE", "#0F2942"),
    make_card(p5, "mc", "_Measures", "Mass Casualty Accidents", 646, 138, 303, 74, 302, "MASS CASUALTY (5+)", "#D97706"),
    make_card(p5, "k100", "_Measures", "Killed per 100 Accidents", 961, 138, 303, 74, 303, "KILLED / 100 ACCIDENTS", "#991B1B"),

    make_chart(p5, "usercombo", "lineClusteredColumnComboChart", "Road User Volume vs Fatality Rate %", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Road User", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]},
        "Y2": {"projections": [meas_ref("_Measures", "Fatality Rate %")]}
    }, 16, 222, 680, 236, 400, sort_field=meas_expr("_Measures", "Total Accidents")),

    make_chart(p5, "causesev", "hundredPercentStackedBarChart", "Severity Mix by Cause (100%)", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Cause", True)]},
        "Series": {"projections": [col_ref("Fact_Accidents", "Severity")]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 708, 222, 556, 236, 401, objects={"dataPoint": severity_color_objects()}),

    make_chart(p5, "weather", "lineClusteredColumnComboChart", "Weather Volume vs Fatality Rate %", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Weather", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]},
        "Y2": {"projections": [meas_ref("_Measures", "Fatality Rate %")]}
    }, 16, 470, 410, 238, 402, sort_field=meas_expr("_Measures", "Total Accidents")),

    make_chart(p5, "casgrp", "clusteredBarChart", "Casualty Severity Distribution (New Field)", {
        "Category": {"projections": [col_ref("Fact_Accidents", "Casualty Group", True)]},
        "Y": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 438, 470, 390, 238, 403, show_labels=True),

    make_chart(p5, "jmat", "pivotTable", "Junction × Congestion Matrix", {
        "Rows": {"projections": [col_ref("Fact_Accidents", "Junction Type", True)]},
        "Columns": {"projections": [col_ref("Fact_Accidents", "Traffic Congestion", True)]},
        "Values": {"projections": [meas_ref("_Measures", "Total Accidents")]}
    }, 840, 470, 424, 238, 404),
]))

# PAGE 6: AI Explorer & Dynamic Insights (The Competition-Winner Page!)
p6 = "p6_ai_explorer"
pages_spec.append((p6, "AI Explorer", [
    make_header(p6, "INTERACTIVE AI EXPLORER  |  DECOMPOSITION TREE & AUTO-INSIGHTS",
                "Click any '+' node inside the Decomposition Tree to drill into root causes of Fatalities dynamically"),
    make_slicer(p6, "yr", "Dim_Date", "Year", 16, 70, 303, 60, 200, "Year"),
    make_slicer(p6, "reg", "Dim_City", "Region", 331, 70, 303, 60, 201, "Region"),
    make_slicer(p6, "road", "Fact_Accidents", "Road Type", 646, 70, 303, 60, 202, "Road Type"),
    make_slicer(p6, "cause", "Fact_Accidents", "Cause", 961, 70, 303, 60, 203, "Cause"),

    # Dynamic Auto-Updating Executive Narrative Card!
    make_card(p6, "narr", "_Measures", "Dynamic Executive Insight", 16, 138, 1248, 74, 300,
              "AUTO-GENERATED INSIGHT (UPDATES LIVE WITH EVERY FILTER)", "#0F2942", font_size=12),

    # AI Decomposition Tree
    make_chart(p6, "decomp", "decompositionTreeVisual", "AI Root-Cause Explorer: Total Killed", {
        "Analyze": {"projections": [meas_ref("_Measures", "Total Killed")]},
        "ExplainBy": {"projections": [
            col_ref("Dim_City", "Region"),
            col_ref("Dim_City", "State"),
            col_ref("Dim_City", "City"),
            col_ref("Fact_Accidents", "Cause"),
            col_ref("Fact_Accidents", "Road User"),
            col_ref("Fact_Accidents", "Road Type"),
            col_ref("Dim_Hour", "TimeBand"),
            col_ref("Dim_Date", "Season"),
            col_ref("Fact_Accidents", "Weather")
        ]}
    }, 16, 222, 680, 486, 400),

    # High-Risk Combinations Scorecard
    make_chart(p6, "combotbl", "tableEx", "High-Risk Cause × Road User × Road Type Combinations", {
        "Values": {"projections": [
            col_ref("Fact_Accidents", "Cause"),
            col_ref("Fact_Accidents", "Road User"),
            col_ref("Fact_Accidents", "Road Type"),
            meas_ref("_Measures", "Total Accidents"),
            meas_ref("_Measures", "Fatality Rate %"),
            meas_ref("_Measures", "Total Killed"),
            meas_ref("_Measures", "Avg Risk Index")
        ]}
    }, 708, 222, 556, 486, 401, sort_field=meas_expr("_Measures", "Total Killed")),
]))

# Write pages.json, page.json, and all visual.json
pages_dir = os.path.join(RPT_DIR, "definition", "pages")
write_json(os.path.join(pages_dir, "pages.json"), {
    "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
    "pageOrder": [p[0] for p in pages_spec],
    "activePageName": pages_spec[0][0]
})

total_vis = 0
for pid, dname, visuals in pages_spec:
    pdir = os.path.join(pages_dir, pid)
    write_json(os.path.join(pdir, "page.json"), {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json",
        "name": pid,
        "displayName": dname,
        "displayOption": "FitToPage",
        "width": 1280,
        "height": 720,
        "objects": {
            "background": [{"properties": {"color": lit_color("#F1F5F9"), "transparency": lit_num(0)}}]
        }
    })
    for vname, vobj in visuals:
        write_json(os.path.join(pdir, "visuals", vname, "visual.json"), vobj)
        total_vis += 1

print(f"SUCCESS: Generated {PROJECT_NAME}.pbip with {len(pages_spec)} pages and {total_vis} visuals.")
print(f"Location: {BASE_DIR}")
