import os, json, re

base = r"C:\Users\GIRISH K B\.gemini\antigravity\scratch\road-accidents-powerbi-v2"
sm_tables = os.path.join(base, "RoadAccidentsDashboard_v2.SemanticModel", "definition", "tables")
model = {}
for fn in os.listdir(sm_tables):
    if not fn.endswith(".tmdl"):
        continue
    t = fn[:-5]
    cols, meas = set(), set()
    with open(os.path.join(sm_tables, fn), "r", encoding="utf-8") as f:
        for line in f:
            mc = re.match(r"^\tcolumn\s+(?:'([^']+)'|([^\s=]+))", line)
            if mc:
                cols.add(mc.group(1) or mc.group(2))
            mm = re.match(r"^\tmeasure\s+(?:'([^']+)'|([^\s=]+))", line)
            if mm:
                meas.add(mm.group(1) or mm.group(2))
    model[t] = (cols, meas)

print("TMDL Model:")
for t in sorted(model):
    c, m = model[t]
    print(f"  {t}: {len(c)} cols, {len(m)} measures")

errs = []
jc = 0
for root, _, files in os.walk(base):
    for fn in files:
        if fn.endswith((".json", ".pbip", ".pbir", ".pbism", ".platform")):
            jc += 1
            with open(os.path.join(root, fn), "r", encoding="utf-8") as f:
                json.load(f)

rpt = os.path.join(base, "RoadAccidentsDashboard_v2.Report", "definition", "pages")
vc = 0
for pid in sorted(os.listdir(rpt)):
    pdir = os.path.join(rpt, pid)
    if not os.path.isdir(pdir):
        continue
    rects = []
    for vid in sorted(os.listdir(os.path.join(pdir, "visuals"))):
        vc += 1
        with open(os.path.join(pdir, "visuals", vid, "visual.json"), "r", encoding="utf-8") as f:
            v = json.load(f)
        p = v["position"]
        x1, y1, x2, y2 = p["x"], p["y"], p["x"] + p["width"], p["y"] + p["height"]
        if x1 < 0 or y1 < 0 or x2 > 1280 or y2 > 720:
            errs.append(f"BOUNDS {pid}/{vid}: {p}")
        for oid, ox1, oy1, ox2, oy2 in rects:
            if x1 < ox2 and x2 > ox1 and y1 < oy2 and y2 > oy1:
                errs.append(f"OVERLAP {pid}: {vid} <-> {oid}")
        rects.append((vid, x1, y1, x2, y2))
        for role, rd in v.get("visual", {}).get("query", {}).get("queryState", {}).items():
            for pr in rd.get("projections", []):
                fld = pr.get("field", {})
                if "Column" in fld:
                    e = fld["Column"]["Expression"]["SourceRef"]["Entity"]
                    prop = fld["Column"]["Property"]
                    if e not in model or prop not in model[e][0]:
                        errs.append(f"MISS_COL {pid}/{vid}: {e}.{prop}")
                if "Measure" in fld:
                    e = fld["Measure"]["Expression"]["SourceRef"]["Entity"]
                    prop = fld["Measure"]["Property"]
                    if e not in model or prop not in model[e][1]:
                        errs.append(f"MISS_MEAS {pid}/{vid}: {e}.{prop}")

print(f"JSON checked: {jc}, Visuals checked: {vc}, Errors: {len(errs)}")
for e in errs:
    print("  ERR:", e)
