"""Water heater (boiler) load workbook - report layout (user 2026-11-03: "format the boiler excel, it is not tidy").
Same calculation as build_boiler_xlsx.py R7 (ASHRAE / ASPE Hospital column, winter inlet 15 C, gas 0.80, 3 overflow
pools at 28 C on heat exchangers), laid out as one readable report: numbered sections stacked top to bottom, short
reference keys [1]..[7]; an assumption gets no reference instead of long source text, references listed at the bottom, A4 print setup.
Sheets: 'Boiler Load' (the report), 'Inputs' (blue = edit, yellow = assumption), 'Pools' (heat calc per pool).
usage: build_boiler_report.py <boiler_split.json> <out.xlsx> [rev]"""
import sys, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.page import PageMargins

D = json.load(open(sys.argv[1])); OUT = sys.argv[2]; REV = sys.argv[3] if len(sys.argv) > 3 else "R8"
NAVY, BAND, LIGHT, KEYF = "1F3864", "D9E1F2", "F2F2F2", "FFF2CC"
F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k)
fill = lambda c: PatternFill("solid", fgColor=c)
thin = Side(style="thin", color="A6A6A6"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
CEN = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
RIGHT = Alignment(horizontal="right", vertical="center")
BLUE, GREEN = "0000FF", "008000"
REFS = [
    ("1", 'ASHRAE Handbook - HVAC Applications, chapter "Service Water Heating", table "Hot-Water Demand per Fixture for '
          'Various Types of Buildings", Hospital column (same table in ASPE Plumbing Engineering Design Handbook Vol. 2, '
          '"Domestic Water Heating Systems"). Approved by the user 2026-11-03.'),
    ("2", "FINAL0.16.dxf - hot valves of the drawing, fixture count audited 2026-11-02; the hot network of FINAL0.20 is identical (compared 2026-11-03)."),
    ("3", "Project rule (user 2026-10-25): 1st + 2nd floors private, ground floor + basement public. Janitor sink = lavatory."),
    ("4", "IPC 501.6: water from a tankless water heater for domestic use not above 140 F (60 C); the ASHRAE table is at 140 F."),
    ("5", "User decisions (not from a code): winter design, cold inlet 15 C; pools 28 C, treated as adult pools (2026-11-03); pools indoor and covered (2026-11-04)."),
    ("6", "User's overflow pool sheets 'WF OF SWIMMING POOL - ...' (applied code: Egyptian Code 301 - Part 3), Overflow Pool Sizing."),
    ("7", "Physical property of water / unit conversion."),
    ("8", "calculations/Hot Water Return Calculation - FINAL0.20 R3.xlsx: heat loss of the circulated supply + the return pipes at 15 C air, winter (ASPE: the heater covers both; assumptions in yellow there)."),
]
wb = Workbook()
R = wb.active; R.title = "Boiler Load"
I = wb.create_sheet("Inputs"); P = wb.create_sheet("Pools")


def cell(ws, ref, v=None, font=None, fill_=None, fmt=None, align=None, border=True):
    c = ws[ref]
    if v is not None: c.value = v
    c.font = font or F()
    if fill_: c.fill = fill(fill_)
    if fmt: c.number_format = fmt
    c.alignment = align or LEFT
    if border: c.border = BOX
    return c


def band(ws, row, c0, c1, text, color=NAVY, fcolor="FFFFFF", size=11, h=22):
    ws.merge_cells(f"{c0}{row}:{c1}{row}")
    c = ws[f"{c0}{row}"]; c.value = text; c.font = F(bold=True, color=fcolor, size=size); c.fill = fill(color)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = h


def head(ws, row, cols, labels, h=30):
    for col, t in zip(cols, labels):
        cell(ws, f"{col}{row}", t, font=F(bold=True), fill_=BAND, align=CEN)
    ws.row_dimensions[row].height = h


def page(ws, last_col, landscape=False):
    ws.sheet_view.showGridLines = False
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins = PageMargins(left=0.5, right=0.5, top=0.6, bottom=0.6)
    ws.print_options.horizontalCentered = True
    ws.column_dimensions["A"].width = 2


# ================================================================== Inputs
for col, w in zip("BCDEF", (46, 12, 12, 7, 60)): I.column_dimensions[col].width = w
band(I, 1, "B", "F", "INPUTS - WATER HEATER LOAD", size=13, h=26)
I.merge_cells("B2:F2"); I["B2"] = "Blue = input (change it here, the whole workbook follows).  Yellow = assumption to confirm."
I["B2"].font = F(italic=True, size=9, color="595959")
head(I, 4, "BCDEF", ["Item", "Value", "Unit", "Ref.", "Note"])
A = {}
irows = [
    ("Hot-water demand per fixture, gal/h at 60 C (140 F) - Hospital column", None),
    ("LAV_PRIV", "Lavatory (basin), private", 2, "gph", "1", ""),
    ("LAV_PUB", "Lavatory (basin), public", 6, "gph", "1", ""),
    ("SHW", "Shower", 75, "gph", "1", ""),
    ("KSINK", "Kitchen sink", 20, "gph", "1", ""),
    ("SSINK", "Service sink", 20, "gph", "1", "CSSD / morgue / cart wash"),
    ("DF", "Demand factor", 0.25, "-", "1", "Probable max. demand = possible max. demand x demand factor"),
    ("SCF", "Storage capacity factor", 0.60, "-", "1", "Storage = probable max. demand x storage capacity factor"),
    ("Temperatures and heater", None),
    ("T_ST", "Hot water storage temperature", 60, "C", "4", ""),
    ("T_IN", "Cold water inlet temperature (winter design)", 15, "C", "5", "Same as the pools' fill water"),
    ("EFF", "Heater thermal efficiency (gas-fired)", 0.80, "-", "", "Non-condensing 0.80-0.90 (low end taken); condensing ~0.95"),
    ("Hot water circulation", None),
    ("HWR", "Heat loss of the circulated supply + return pipes", 63.4, "kW", "8", "Summary sheet of the return workbook; retype here if it changes"),
    ("Properties and conversions", None),
    ("CP", "Specific heat of water", 4.186, "kJ/kg.K", "7", ""),
    ("RHO", "Density of water", 1.0, "kg/L", "7", "0.983 at 60 C; 1.0 rounded up (conservative)"),
    ("GAL", "US gallon", 3.785411784, "L/gal", "7", ""),
    ("LBG", "Weight of water", 8.33, "lb/gal", "7", "For the check in US units"),
    ("BTU", "1 kW", 3412.14, "Btu/h", "7", "For the check in US units"),
]
r = 5
for it in irows:
    if it[1] is None:
        I.merge_cells(f"B{r}:F{r}"); cell(I, f"B{r}", it[0], font=F(bold=True), fill_=LIGHT)
        for col in "CDEF": I[f"{col}{r}"].border = BOX
        r += 1; continue
    key, name, v, unit, ref, note = it
    cell(I, f"B{r}", name)
    cell(I, f"C{r}", v, font=F(color=BLUE), fill_="FFFF00" if key == "EFF" else None, align=RIGHT,
         fmt="0.000" if isinstance(v, float) and v < 10 and v != round(v, 2) else ("0.00" if isinstance(v, float) else "0"))
    cell(I, f"D{r}", unit, align=CEN); cell(I, f"E{r}", f"[{ref}]" if ref else "", align=CEN); cell(I, f"F{r}", note, font=F(size=9))
    A[key] = f"Inputs!$C${r}"; I.row_dimensions[r].height = 18
    r += 1
I.freeze_panes = "B5"; page(I, "F")

# ================================================================== Pools (one column per pool)
for col, w in zip("BCDEFGH", (44, 13, 13, 13, 11, 9, 7)): P.column_dimensions[col].width = w
band(P, 1, "B", "H", "SWIMMING POOLS (OVERFLOW) - HEATING LOAD PER POOL", size=13, h=26)
P.merge_cells("B2:H2"); P["B2"] = ("Heated by the building boiler through one heat exchanger per pool. Method and inputs: the user's overflow "
                                   "pool sheets [6]; water 28 C, every pool as an adult pool [5].")
P["B2"].font = F(italic=True, size=9, color="595959"); P["B2"].alignment = LEFT; P.row_dimensions[2].height = 26
head(P, 4, "BCDEFGH", ["Item", "Pool 1 - Adult", "Pool 2 - Adult", "Pool 3 - Small (as adult)", "Total", "Unit", "Ref."])
SUM = lambda r: f"=SUM(C{r}:E{r})"
prow = [  # row, item, (p1, p2, p3), total, unit, ref, fmt, input?
    (5, "Pool data",),
    (6, "Pool type", ("Adult", "Adult", "Adult"), None, "-", "5", "@", True),
    (7, "Length", (12.5, 12.5, 6.0), None, "m", "6", "0.00", True),
    (8, "Width", (6.0, 6.0, 4.75), None, "m", "6", "0.00", True),
    (9, "Average depth", (1.2, 1.2, 0.8), None, "m", "6", "0.00", True),
    (10, "Water surface area  A", tuple(f"={c}7*{c}8" for c in "CDE"), SUM(10), "m2", "", "0.0", False),
    (11, "Volume  V", tuple(f"={c}10*{c}9" for c in "CDE"), SUM(11), "m3", "", "0.0", False),
    (12, "01  Heat-up rate   q1 = rho x Cp x V x (Ti - Tf) / (t x 3600)",),
    (13, "Water density  rho", (1000, 1000, 1000), None, "kg/m3", "7", "0", True),
    (14, "Specific heat  Cp", (f"={A['CP']}",) * 3, None, "kJ/kg.K", "7", "0.000", False),
    (15, "Initial (fill) water temperature  Tf", (15, 15, 15), None, "C", "6", "0", True),
    (16, "Pool water temperature  Ti", (28, 28, 28), None, "C", "5", "0", True),
    (17, "Heat-up time  t", (48, 48, 48), None, "h", "6", "0", True),
    (18, "Heat-up rate  q1  (rounded up)", tuple(f"=ROUNDUP({c}13*{c}14*{c}11*({c}16-{c}15)/({c}17*3600),0)" for c in "CDE"),
     SUM(18), "kW", "6", "#,##0", False),
    (19, "02  Surface heat loss   q2 = U x A x (Tp - Ta) x wind factor",),
    (20, "Surface heat transfer coefficient  U", (0.06, 0.06, 0.06), None, "kW/m2.K", "6", "0.00", True),
    (21, "Pool water temperature  Tp", tuple(f"={c}16" for c in "CDE"), None, "C", "5", "0", False),
    (22, "Hall air temperature  Ta", (22, 22, 22), None, "C", "6", "0", True),
    (23, "Pool surface (indoor, covered)", ("Covered",) * 3, None, "-", "5", "@", True),
    (24, "Wind velocity", (3.5, 3.5, 3.5), None, "mph", "6", "0.0", True),
    (25, "Wind factor  (3.5 mph 0.75 / 5 mph 1.25 / covered 0.5)",
     tuple(f'=IF({c}23="Covered",0.5,IF({c}24<=3.5,0.75,IF({c}24<=5,1.25,2)))' for c in "CDE"), None, "-", "6", "0.00", False),
    (26, "Surface heat loss  q2  (keeps 28 C, rounded up)", tuple(f"=ROUNDUP({c}20*{c}10*({c}21-{c}22)*{c}25,0)" for c in "CDE"),
     SUM(26), "kW", "6", "#,##0", False),
    (27, "03  Total",),
    (28, "Heat exchanger capacity  qt = q1 + q2", tuple(f"={c}18+{c}26" for c in "CDE"), SUM(28), "kW", "6", "#,##0", False),
]
for it in prow:
    r = it[0]
    if len(it) == 2:
        P.merge_cells(f"B{r}:H{r}"); cell(P, f"B{r}", it[1], font=F(bold=True), fill_=LIGHT)
        for col in "CDEFGH": P[f"{col}{r}"].border = BOX
        P.row_dimensions[r].height = 20; continue
    _, item, vals, tot, unit, ref, fmt, inp = it
    key = r in (18, 26, 28)
    cell(P, f"B{r}", item, font=F(bold=key))
    for c, v in zip("CDE", vals):
        cell(P, f"{c}{r}", v, font=F(color=BLUE if inp else "000000", bold=key), fmt=fmt, align=CEN, fill_=KEYF if key else None)
    cell(P, f"F{r}", tot, font=F(bold=True), fmt=fmt, align=CEN, fill_=KEYF if tot else None)
    cell(P, f"G{r}", unit, align=CEN); cell(P, f"H{r}", f"[{ref}]" if ref else "", align=CEN)
    P.row_dimensions[r].height = 18
P.merge_cells("B30:H31")
P["B30"] = ("q2 runs all the time with the domestic hot water and is added to the boiler. q1 (first fill / after draining, 48 h) "
            "runs once, when the hot water demand is low (night, DHW priority); each heat exchanger is sized on its qt.")
P["B30"].font = F(size=9, italic=True, color="595959"); P["B30"].alignment = LEFT
P.freeze_panes = "C5"; page(P, "H")

# ================================================================== Boiler Load (the report)
for col, w in zip("BCDEFG", (44, 14, 12, 14, 14, 7)): R.column_dimensions[col].width = w
band(R, 1, "B", "G", "WATER HEATER (BOILER) LOAD CALCULATION", size=14, h=30)
R.merge_cells("B2:G2"); R["B2"] = f"Rehabilitation Center - Hospital   |   Drawing: FINAL0.20   |   Rev. {REV}   |   2026-11-04"
R["B2"].font = F(bold=True, size=10, color=NAVY); R["B2"].alignment = LEFT; R.row_dimensions[2].height = 18
R.merge_cells("B3:G3"); R["B3"] = ("Domestic hot water by the ASHRAE / ASPE fixture method (Hospital column) + 3 overflow pools on heat "
                                   "exchangers + the pipe heat loss of the hot water circulation. Blue values are edited on 'Inputs' / 'Pools'; references [n] at the bottom.")
R["B3"].font = F(italic=True, size=9, color="595959"); R["B3"].alignment = LEFT; R.row_dimensions[3].height = 26

# 1. fixtures
band(R, 5, "B", "G", "1.  HOT FIXTURES - POSSIBLE MAXIMUM DEMAND")
head(R, 6, "BCDEFG", ["Fixture (table row)", "Private / public", "No. of fixtures", "gph per fixture", "Possible demand (gph)", "Ref."])
FL = ("f2", "f1", "gf", "b")
KIND = [("Lavatory (basin), private", "Private", "LAV_PRIV", "LAV", ("f2", "f1")),
        ("Lavatory (basin), public", "Public", "LAV_PUB", "LAV", ("gf", "b")),
        ("Shower", "-", "SHW", "SHW", FL), ("Kitchen sink", "-", "KSINK", "KSINK", FL), ("Service sink", "-", "SSINK", "SSINK", FL)]
for k, (name, cls, ikey, kind, fls) in enumerate(KIND):
    r = 7 + k
    n = sum(D[fl].get(ln, {}).get(kind, 0) for fl in fls for ln in ("1", "2"))
    cell(R, f"B{r}", name); cell(R, f"C{r}", cls, align=CEN)
    cell(R, f"D{r}", n, font=F(color=BLUE), fmt="#,##0", align=CEN)
    cell(R, f"E{r}", f"={A[ikey]}", font=F(color=GREEN), fmt="0", align=CEN)
    cell(R, f"F{r}", f"=D{r}*E{r}", fmt="#,##0", align=CEN)
    cell(R, f"G{r}", "[1] [2]" if k else "[1] [2] [3]", align=CEN, font=F(size=9))
    R.row_dimensions[r].height = 18
cell(R, "B12", "Total", font=F(bold=True), fill_=KEYF); cell(R, "C12", "", fill_=KEYF)
cell(R, "D12", "=SUM(D7:D11)", font=F(bold=True), fmt="#,##0", align=CEN, fill_=KEYF)
cell(R, "E12", "", fill_=KEYF)
cell(R, "F12", "=SUM(F7:F11)", font=F(bold=True), fmt="#,##0", align=CEN, fill_=KEYF); cell(R, "G12", "", fill_=KEYF)
R.row_dimensions[12].height = 20

# 2. domestic hot water
band(R, 14, "B", "G", "2.  DOMESTIC HOT WATER (DHW) - HEATER RECOVERY, STORAGE AND OUTPUT")
head(R, 15, "BCDEFG", ["Item", "Value", "Unit", "Calculation", "", "Ref."])
R.merge_cells("E15:F15")
dhw = [  # row, item, formula, unit, how, ref, fmt, key
    (16, "Possible maximum demand", "=F12", "gph", "Section 1 total", "1", "#,##0", False),
    (17, "Demand factor", f"={A['DF']}", "-", "", "1", "0.00", False),
    (18, "Probable maximum demand = heater recovery", "=C16*C17", "gph", "possible x demand factor", "1", "#,##0", True),
    (19, "", f"=C18*{A['GAL']}", "L/h", "x 3.785 L/gal", "7", "#,##0", False),
    (20, "", "=C19/1000", "m3/h", "", "7", "0.0", True),
    (21, "Mass flow", f"=C19/3600*{A['RHO']}", "kg/s", "L/h / 3600 x density", "7", "0.00", False),
    (22, "Storage capacity factor", f"={A['SCF']}", "-", "", "1", "0.00", False),
    (23, "Storage volume", "=C18*C22", "gal", "recovery x storage factor", "1", "#,##0", False),
    (24, "", f"=C23*{A['GAL']}/1000", "m3", "x 3.785 / 1000 (net)", "7", "0.0", True),
    (25, "Cold water inlet temperature (winter)", f"={A['T_IN']}", "C", "", "5", "0", False),
    (26, "Hot water storage temperature", f"={A['T_ST']}", "C", "", "4", "0", False),
    (27, "Temperature rise  dT", "=C26-C25", "K", "storage - inlet", "", "0", False),
    (28, "DHW heater output", f"=C21*{A['CP']}*C27", "kW", "Q = m x Cp x dT", "7", "#,##0", True),
    (29, "Check in US units", f"=C18*{A['LBG']}*C27*1.8/{A['BTU']}", "kW", "gph x 8.33 x dT(F) / 3412", "7", "#,##0", False),
]
for r, item, f, unit, how, ref, fmt, key in dhw:
    cell(R, f"B{r}", item, font=F(bold=key))
    cell(R, f"C{r}", f, font=F(bold=key), fmt=fmt, align=RIGHT, fill_=KEYF if key else None)
    cell(R, f"D{r}", unit, align=CEN)
    R.merge_cells(f"E{r}:F{r}"); cell(R, f"E{r}", how, font=F(size=9)); R[f"F{r}"].border = BOX
    cell(R, f"G{r}", f"[{ref}]" if ref else "", align=CEN, font=F(size=9))
    R.row_dimensions[r].height = 18
R["C29"].font = F(italic=True, color="595959"); R["B29"].font = F(italic=True, color="595959")

# 3. pools
band(R, 31, "B", "G", "3.  SWIMMING POOLS (OVERFLOW) - HEAT EXCHANGERS ON THE BOILER")
head(R, 32, "BCDEFG", ["Pool", "Size L x W x D (m)", "Heat-up q1 (kW)", "Surface loss q2 (kW)", "Heat exchanger qt (kW)", "Ref."], h=42)
for k, (name, col) in enumerate((("Pool 1 - Adult", "C"), ("Pool 2 - Adult", "D"), ("Pool 3 - Small (as adult)", "E"))):
    r = 33 + k
    cell(R, f"B{r}", name)
    cell(R, f"C{r}", f'=TEXT(Pools!{col}7,"0.0#")&" x "&TEXT(Pools!{col}8,"0.0#")&" x "&TEXT(Pools!{col}9,"0.0#")', align=CEN, font=F(color=GREEN))
    for c, src in zip("DEF", (18, 26, 28)):
        cell(R, f"{c}{r}", f"=Pools!{col}{src}", fmt="#,##0", align=CEN, font=F(color=GREEN))
    cell(R, f"G{r}", "[5] [6]", align=CEN, font=F(size=9)); R.row_dimensions[r].height = 18
cell(R, "B36", "Total (3 pools)", font=F(bold=True), fill_=KEYF); cell(R, "C36", "", fill_=KEYF)
for c in "DEF": cell(R, f"{c}36", f"=SUM({c}33:{c}35)", font=F(bold=True), fmt="#,##0", align=CEN, fill_=KEYF)
cell(R, "G36", "", fill_=KEYF); R.row_dimensions[36].height = 20

# 4. boiler total
band(R, 38, "B", "G", "4.  BOILER TOTAL  (DHW + POOLS + CIRCULATION)")
head(R, 39, "BCDEFG", ["Item", "Value", "Unit", "Calculation", "", "Ref."])
R.merge_cells("E39:F39")
tot = [
    (40, "DHW heater output", "=C28", "kW", "Section 2", "", "#,##0", False),
    (41, "Pools - surface heat loss q2 (runs with the DHW)", "=E36", "kW", "Section 3", "6", "#,##0", False),
    (42, "Hot water circulation - supply + return pipe loss (runs all the time)", f"={A['HWR']}", "kW", "Return workbook", "8", "#,##0", False),
    (43, "BOILER OUTPUT", "=C40+C41+C42", "kW", "DHW + pools q2 + circulation", "", "#,##0", True),
    (44, "Heater thermal efficiency (gas-fired)", f"={A['EFF']}", "-", "ASSUMPTION - catalogue value", "", "0.00", False),
    (45, "BOILER GAS INPUT", "=C43/C44", "kW", "output / efficiency", "", "#,##0", True),
    (46, "Check: pools heat-up + loss (qt), once, at night", "=F36", "kW", "Section 3", "6", "#,##0", False),
    (47, "Check: boiler output >= pools heat-up", '=IF(C43>=C46,"OK","NOT OK")', "", "", "", "@", False),
]
for r, item, f, unit, how, ref, fmt, key in tot:
    cell(R, f"B{r}", item, font=F(bold=key, size=11 if key else 10), fill_=NAVY if key else None)
    if key: R[f"B{r}"].font = F(bold=True, size=11, color="FFFFFF")
    cell(R, f"C{r}", f, font=F(bold=True, size=12) if key else F(), fmt=fmt, align=RIGHT if fmt != "@" else CEN,
         fill_="FFD966" if key else None)
    cell(R, f"D{r}", unit, align=CEN, font=F(bold=key))
    R.merge_cells(f"E{r}:F{r}"); cell(R, f"E{r}", how, font=F(size=9)); R[f"F{r}"].border = BOX
    cell(R, f"G{r}", f"[{ref}]" if ref else "", align=CEN, font=F(size=9))
    R.row_dimensions[r].height = 24 if key else 18
R["C47"].font = F(bold=True, color="008000")

# references + notes
band(R, 49, "B", "G", "REFERENCES", color=BAND, fcolor=NAVY, size=10, h=20)
for k, (n, txt) in enumerate(REFS):
    r = 50 + k
    cell(R, f"B{r}", f"[{n}]  {txt}", font=F(size=9), border=False); R.merge_cells(f"B{r}:G{r}")
    R.row_dimensions[r].height = 40 if len(txt) > 200 else (26 if len(txt) > 100 else 15)
r = 50 + len(REFS) + 1
band(R, r, "B", "G", "NOTES", color=BAND, fcolor=NAVY, size=10, h=20)
notes = ["The pipe sizes (WSFU, IPC Appendix E) are an instantaneous flow and are not used for the heater.",
         "Storage is net; the tank's nominal volume per the supplier's usable fraction.",
         "Yellow on 'Inputs' = assumption to confirm (heater efficiency)."]
for k, t in enumerate(notes):
    cell(R, f"B{r + 1 + k}", f"-  {t}", font=F(size=9), border=False); R.merge_cells(f"B{r + 1 + k}:G{r + 1 + k}")
R.freeze_panes = "B4"; page(R, "G"); R.page_setup.fitToHeight = 1
R.print_title_rows = "1:2"
wb.active = 0
wb.save(OUT)
print("saved", OUT)
