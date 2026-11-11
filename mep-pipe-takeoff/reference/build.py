"""REHAB FINAL.dxf pipe take-off: lengths + diameters only (user 2026-11-05). usage: build.py <out.xlsx>"""
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
T = json.load(open("final/takeoff.json")); R = json.load(open("final/result.json")); DR = json.load(open("final/drops.json"))["drops"]; OUT = sys.argv[1]
NAVY, BAND, KEYF = "1F3864", "D9E1F2", "FFF2CC"
F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k); fill = lambda c: PatternFill("solid", fgColor=c)
thin = Side(style="thin", color="A6A6A6"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin); CEN = Alignment(horizontal="center", vertical="center", wrap_text=True)
RIS = {"C": {75: 4, 90: 4, 110: 16, 160: 20, 200: 12}, "H": {63: 4, 75: 12, 90: 8, 110: 8}}   # riser tags x floor heights; Ø200 = lifting main GF to roof
LIFT = {"646CDE", "646CDF", "64666A", "646CC3", "646CC7", "646668", "64665A", "64665B", "64665C", "646667", "646CEC"}
LR = round(sum(x["L"] for x in T["roof"] if x["h"] in LIFT), 2); LG = T["floors"]["gf"].get("C|200", 0)
R["roof"]["200"] -= LR; T["floors"]["gf"]["C|200"] = 0; RIS["C"][200] = 0
print("lifting roof", LR, "GF", LG, "riser 12 total", round(LR + LG + 12, 1), "rest of the PPR Ø200", round(R["roof"]["200"], 1))
SIZES = [25, 32, 40, 50, 63, 75, 90, 110, 160, 200]; FL = ("f2", "f1", "gf", "b")
wb = Workbook(); S = wb.active; S.title = "Summary"; D = wb.create_sheet("By floor")
def cell(ws, ref, v, bold=False, fl=None, fmt=None):
    c = ws[ref]; c.value = v; c.font = F(bold=bold); c.border = BOX; c.alignment = CEN
    if fl: c.fill = fill(fl)
    if fmt: c.number_format = fmt
def title(ws, c1, text):
    ws.merge_cells(f"B1:{c1}1"); c = ws["B1"]; c.value = text; c.font = F(bold=True, color="FFFFFF", size=13); c.fill = fill(NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1); ws.row_dimensions[1].height = 28
    ws.sheet_view.showGridLines = False; ws.column_dimensions["A"].width = 2; ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True
title(D, "M", "PIPE LENGTHS PER FLOOR (m)  -  REHAB FINAL.dxf")
for col, w in zip("BCDEFGHIJKLM", (9, 8, 9, 9, 9, 9, 10, 8, 8, 9, 9, 11)): D.column_dimensions[col].width = w
for col, t in zip("BCDEFGHIJKLM", ("Service", "Size (mm)", "Roof", "2nd", "1st", "Ground", "Basement", "Risers", "No. of drops", "Drops (m)", "Off-site", "Total")): cell(D, f"{col}3", t, True, BAND)
r = 4; ROW = {}
for svc, name in (("C", "Cold"), ("H", "Hot")):
    for od in SIZES:
        vals = [R["roof"].get(str(od), 0) if svc == "C" else 0] + [T["floors"][f].get(f"{svc}|{od}", 0) for f in FL] + [RIS[svc].get(od, 0)]
        if not any(vals): continue
        cell(D, f"B{r}", name); cell(D, f"C{r}", od, True)
        for col, v in zip("DEFGHI", vals): cell(D, f"{col}{r}", round(v, 1), fmt="#,##0.0")
        n = DR.get(f"{svc}|{od}", 0)
        cell(D, f"J{r}", n, fmt="#,##0"); cell(D, f"K{r}", f"=J{r}*2.8", fmt="#,##0.0")
        cell(D, f"L{r}", 0, fmt="#,##0.0")
        cell(D, f"M{r}", f"=SUM(D{r}:I{r})+K{r}+L{r}", True, KEYF, "#,##0.0"); ROW[(svc, od)] = r; r += 1
OFF = round(281 - LR - LG - 12, 1)
cell(D, f"B{r}", "HDPE"); cell(D, f"C{r}", 200, True)
for col, v in zip("DEFGHIJKL", (LR, 0, 0, LG, 0, 12, 0, 0, OFF)): cell(D, f"{col}{r}", round(v, 1), fmt="#,##0.0")
cell(D, f"M{r}", f"=SUM(D{r}:I{r})+K{r}+L{r}", True, KEYF, "#,##0.0"); ROW[("HD", 200)] = r; r += 1
cell(D, f"B{r}", "Total", True, KEYF); cell(D, f"C{r}", "", fl=KEYF)
for col in "DEFGHIJKLM": cell(D, f"{col}{r}", f"=SUM({col}4:{col}{r - 1})", True, KEYF, "#,##0.0")
title(S, "F", "PIPE TAKE-OFF  -  REHAB FINAL.dxf")
for col, w in zip("BCDEF", (14, 13, 13, 14, 14)): S.column_dimensions[col].width = w
for col, t in zip("BCDEF", ("Size (mm)", "Cold PPR (m)", "Hot PPR (m)", "Lifting line HDPE (m)", "Total (m)")): cell(S, f"{col}3", t, True, BAND)
r = 4
for od in SIZES:
    cell(S, f"B{r}", f"Ø{od}", True)
    for col, k in zip("CDE", ("C", "H", "HD")):
        cell(S, f"{col}{r}", f"='By floor'!M{ROW[(k, od)]}" if (k, od) in ROW else 0, fmt="#,##0")
    cell(S, f"F{r}", f"=SUM(C{r}:E{r})", True, fmt="#,##0"); r += 1
cell(S, f"B{r}", "Total", True, KEYF)
for col in "CDEF": cell(S, f"{col}{r}", f"=SUM({col}4:{col}{r - 1})", True, KEYF, "#,##0")
wb.save(OUT); print("saved", OUT)
