# Default Values

Standing defaults the skill uses unless the user overrides. Pulled from common KSA /
GCC engineering practice for Daycare / Office / Light Hazard occupancies.

---

## Project Defaults (Phase 1)

| Field | Default |
|---|---|
| Document Type | "Basis of Design Report (BODR) — [Discipline]" |
| Discipline labels | "Fire Fighting (FF)" / "Mechanical (HVAC)" / "Plumbing (PL)" |
| LOD | "Concept Design" |
| Prepared By | "MEP Engineer" |
| Revision | "R00 — Initial Issue" |
| Header company logos | OSOOL (left) + SHEC (right) — same as existing template |
| Header footer | "MEP BODR \| [Project Name] \| [Country Code]" |

---

## Fire Protection Defaults (Phase 3)

### Hazard Classification by Building Type
| Building Type | Default Hazard |
|---|---|
| Daycare / School / Educational | Light Hazard |
| Office | Light Hazard |
| Residential | Light Hazard |
| Retail (small) | Light Hazard |
| Retail (large) | Ordinary Hazard Group 1 |
| Warehouse | Ordinary Hazard Group 2 or higher (ask) |
| Industrial | Ask user — varies by process |
| Parking | Ordinary Hazard Group 1 (enclosed) |
| Healthcare | Light Hazard (patient areas) |
| Hotel | Light Hazard |

### Sprinkler Design Parameters (Light Hazard)
Per NFPA 13 (2025) Table 19.2.3.1.1 (single-point design criteria) and
Table 10.2.4.2.1(a) (coverage):

| Parameter | Default |
|---|---|
| Design Density (D) | 0.10 gpm/ft² |
| Design Area (A_design) | 1500 ft² (≈ 139 m²) |
| Coverage Area per Sprinkler (A_s) | 225 ft² (≈ 20.9 m²) |
| Flow per Head (q) = D × A_s | 22.5 gpm |
| Most Remote Area Heads (N) | 14 (typical applied) |

### Sprinkler Design Parameters (Ordinary Hazard Group 1)
| Parameter | Default |
|---|---|
| Design Density (D) | 0.15 gpm/ft² |
| Design Area (A_design) | 1500 ft² |
| Coverage Area per Sprinkler (A_s) | 130 ft² |
| Flow per Head (q) | 19.5 gpm |

### Sprinkler Design Parameters (Ordinary Hazard Group 2)
| Parameter | Default |
|---|---|
| Design Density (D) | 0.20 gpm/ft² |
| Design Area (A_design) | 1500 ft² |
| Coverage Area per Sprinkler (A_s) | 130 ft² |
| Flow per Head (q) | 26 gpm |

### Pump Capacity (Standard Round-Up Sizes)
500 / 750 / 1000 / 1500 / 2000 gpm — round calculated demand UP to nearest standard.

### Fire Tank Defaults
Minimum durations per NFPA 13 (2025) Table 19.2.3.1.2 (Light 30 min /
Ordinary 60–90 min / Extra 90–120 min); project defaults are conservative:

| Parameter | Default |
|---|---|
| Duration (Light) | 60 min (2× the 30-min NFPA 13 minimum) |
| Duration (Ordinary 1) | 60–90 min |
| Duration (Ordinary 2) | 90 min |

### Fire Hose Cabinet Defaults (SBC 801 §905.5 / NFPA 14-2024)
| Parameter | Default |
|---|---|
| Hose Diameter | 1½ inch (40 mm) |
| Hose Length | 30 m (100 ft) max |
| Coverage Radius | 9.1 m (30 ft) from nozzle (SBC 801 §905.5) |
| Mounting Height (valve center) | 1,200–1,500 mm AFF (within the 900–1,500 mm range of NFPA 14 §7.3.1) |

### Portable Fire Extinguisher Defaults (NFPA 10-2026)
| Parameter | Default (Light Hazard) |
|---|---|
| Max Travel Distance (Class A) | 22.9 m (75 ft) — Table 6.2.1.1 |
| Min Class A Rating | 2-A — Table 6.2.1.1 |
| Max Floor Area per Unit of A | 3,000 ft² (279 m²) — Table 6.2.1.1 |
| Class C Coverage | IT & Electrical Rooms — §6.4.1 |
| Mounting Height | 1,000–1,500 mm AFF to top (code max: top ≤ 1,530 mm, bottom ≥ 102 mm — §6.1.3.8) |
| Inspection | Monthly visual / Annual maintenance — Ch. 7 |

For Ordinary Hazard (Class A): min 2-A rating, 1,500 ft² per unit of A, max
travel still 75 ft (Table 6.2.1.1). Note: the shorter 30/50 ft travel
distances apply to Class B hazards (Table 6.3.1.1), not Class A.

---

## HVAC Defaults (Phase 4)

### System Type by Building Size
| Conditioned Area | Recommended Default |
|---|---|
| < 1,000 m² | VRF |
| 1,000 – 5,000 m² | VRF or Chilled Water (ask) |
| > 5,000 m² | Chilled Water (primary recommendation) |

### Fresh Air Fraction
| Application | Default |
|---|---|
| Standard educational / office | 20% |
| Healthcare (general) | 30% |
| Healthcare (operating rooms) | 100% |
| Dense occupancy (auditoriums) | 25–30% |

### Cooling Load Rule-of-Thumb (W/m² for KSA climate)
Use these only if user explicitly wants to compute from a W/m² value rather than
providing the TR directly. Multiply by area to get W, then divide by 3517 to get TR.

| Space Type | W/m² (typical KSA) |
|---|---|
| Classroom | 150–180 |
| Office | 120–150 |
| Corridor | 80–100 |
| Reception / Entrance with glazing | 200–250 |
| Indoor Play Area | 180–220 |
| Library | 130–160 |
| Kitchen (light) | 200–250 |
| Storage | 50–80 |
| IT/Server Room | 500–1000 (equipment-driven) |
| Electrical Room | 200–300 (equipment-driven) |

**Important**: never apply these silently. Ask the user first if they want
rule-of-thumb W/m² conversion, or if they prefer to give TR directly.

### Equipment Locations (Defaults)
- VRF ODU: "Rooftop — TBC with Architectural team"
- AHU: "Rooftop — TBC with Architectural team"
- Mechanical Room: "TBC — Architectural coordination required"
- Main duct shafts: "TBC — to be shown on HVAC coordination drawings"

### Variance Note
Always include the ±25% HAP variance note (see `notes_library.md`).

---

## Plumbing Defaults (Phase 5)

### Per-Capita Consumption (KSA / GCC / Egypt)
See `fixture_units.md` for the full table. Defaults for Daycare:
- Children: 50 L/person/day
- Staff: 100 L/person/day

### Water Storage Tank
| Parameter | Default |
|---|---|
| Safety Factor | 1.5 (daily demand + 50% reserve) — regional municipal practice, NOT a code clause; confirm with local authority |
| Material | GRP (Glass Reinforced Plastic) — subject to confirmation |

### Pipe Sizes (typical Light occupancy)
Slopes per SBC 701 (2024) Table 704.1; on UPC projects see the UPC note in
`fixture_units.md`:

| System | Default |
|---|---|
| Main building drain | 100 mm (4") minimum |
| Min slope (2½" and smaller) | 2% (1/4" per ft) |
| Min slope (3"–6" pipes) | 1% (1/8" per ft) |

### Equipment Locations (Defaults)
- Water storage tank: "TBC — Architectural & Structural coordination required"
- Pump room: "TBC — Architectural coordination required"
- Pipe shafts: "TBC — to be shown on plumbing coordination drawings"

---

## Calculation Formulas

These are arithmetic the skill performs automatically — never asks the user for the
result, only for the inputs.

### Fire Protection
```
Flow per Head (q):           q = D × A_s            [gpm]
Total Design Flow (Q):       Q = N × q              [gpm]
Tank Volume (V):             V = Q_applied × T      [gallons]
V (SI):                      V_m3 = V × 0.003785    [m³]
Min Heads (calc):            N_min = A_design / A_s [head]
```

### HVAC
```
Total Conditioned Area:      sum of all zone areas with HVAC service
Total Cooling Load:          sum of all zone TR values
TR from W/m²:                TR = (Area_m² × W/m²) / 3517
```

### Plumbing
```
Total WSFU:                  sum(count × WSFU_per_unit) per fixture type
Total DFU:                   sum(count × DFU_per_unit) per fixture type
Total Daily Demand:          sum(occupant_count × L/p/d) [L/day]
Tank Volume:                 Daily Demand × Safety Factor [L → m³ by /1000]
Design Flow Rate:            Hunter's curve interpolation from WSFU
```
