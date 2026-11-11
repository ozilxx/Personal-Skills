"""One pump calculation = one short workbook, one table (proven: Rehab lifting R4 / booster R3, 2026-11-05).
Input JSON: {"title": "...", "subtitle": "...", "rows": [[key, label, value, unit, note, number_format, kind], ...]}
  value: a number, text, or a formula "=..." using {key} for other rows' cells; the word "MOTOR" = next standard motor
  size >= 1.15 x the row with key "P" (shaft power, kW).
  kind: "in" input (blue), "as" assumption (blue on yellow), "key" result (bold, light yellow), "" plain.
usage: python build_pump.py <input.json> <out.xlsx>   (then recalc with Excel COM in its own instance)"""
import sys, json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

NAVY, BAND, KEYF = "1F3864", "D9E1F2", "FFF2CC"
F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k)
fill = lambda c: PatternFill("solid", fgColor=c)
thin = Side(style="thin", color="A6A6A6"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True); CEN = Alignment(horizontal="center", vertical="center")
RIGHT = Alignment(horizontal="right", vertical="center")
MOTORS = "{{0.37,0.55,0.75,1.1,1.5,2.2,3,4,5.5,7.5,11,15,18.5,22,30,37,45,55,75,90,110,132,160}}"
MOTOR = f"=INDEX({MOTORS},MATCH(TRUE,INDEX({MOTORS}>={{P}}*1.15,0),0))"


def build(path, title, subtitle, rows):
    wb = Workbook(); ws = wb.active; ws.title = title.split(" - ")[0].title()[:30]
    for col, w in zip("ABCDE", (2, 46, 12, 8, 44)): ws.column_dimensions[col].width = w
    ws.merge_cells("B1:E1"); c = ws["B1"]; c.value = title; c.font = F(bold=True, color="FFFFFF", size=13); c.fill = fill(NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1); ws.row_dimensions[1].height = 28
    ws.merge_cells("B2:E2"); ws["B2"] = subtitle + "  |  Blue = input, yellow = assumption"
    ws["B2"].font = F(italic=True, size=9, color="595959")
    for col, t in zip("BCDE", ("Item", "Value", "Unit", "Note")):
        c = ws[f"{col}4"]; c.value = t; c.font = F(bold=True); c.fill = fill(BAND); c.border = BOX; c.alignment = CEN
    names = {x[0]: f"$C${5 + i}" for i, x in enumerate(rows)}
    for i, (key, label, v, unit, note, fmt, kind) in enumerate(rows):
        r = 5 + i; k = kind == "key"
        if v == "MOTOR": v = MOTOR
        if isinstance(v, str) and v.startswith("="): v = v.format(**names)
        a = ws[f"B{r}"]; a.value = label; a.font = F(bold=k); a.border = BOX; a.alignment = LEFT
        c = ws[f"C{r}"]; c.value = v; c.number_format = fmt or "General"; c.border = BOX; c.alignment = RIGHT
        c.font = F(bold=k, color="0000FF" if kind in ("in", "as") else "000000")
        if kind == "as": c.fill = fill("FFFF00")
        if k: c.fill = fill(KEYF)
        d = ws[f"D{r}"]; d.value = unit; d.font = F(size=9); d.border = BOX; d.alignment = CEN
        e = ws[f"E{r}"]; e.value = note; e.font = F(size=9); e.border = BOX; e.alignment = LEFT
    ws.sheet_view.showGridLines = False; ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path); print("saved", path)


if __name__ == "__main__":
    J = json.load(open(sys.argv[1], encoding="utf-8"))
    build(sys.argv[2], J["title"], J.get("subtitle", ""), J["rows"])
