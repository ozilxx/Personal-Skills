---
name: cad-design-ai-skills
description: Mechanical-side MEP reference library (no electrical design) - plumbing and firefighting design checklist, HVAC and ventilation takeoff, AC/HVAC and pump motor power interface, general MEP quantity-takeoff and BOQ structure, fitting derivation rules, rate analysis, and headless CAD/DXF/DWG automation tricks (ezdxf, AutoCAD COM, openpyxl). Use for a plumbing/HVAC/firefighting design check, an MEP BOQ layout or rate analysis, fittings estimated from pipe lengths, or scripting DXF/DWG reading and batch processing. Do NOT use for a pipe take-off from a water-supply drawing (use mep-pipe-takeoff) or for pump sizing (use mep-pump-calcs).
---

# CAD Design AI Skills (mechanical and shared parts only)

Source: https://github.com/wabdelgilil/cad-design-ai-skills (MIT). Electrical-only content was removed on purpose; only the plumbing, firefighting, HVAC, shared electrical-mechanical (AC and motor power) and general QTO/CAD parts are kept.

## Codes and prices: read first

- The source author writes for Saudi projects (SBC 701/801, SEC) with prices in SAR. **The user's projects follow IPC + the Egyptian code.** Use values here only as a cross-check or rule of thumb. When they differ from IPC or the Egyptian code, the code wins: say which value you used and why.
- Never put an SAR price from these files into a deliverable as a rate. Use the rate-analysis METHOD only, and ask the user for local rates.
- Final engineering calculations and code decisions stay with the user's own design basis.

## How to use

Read only the files that match the task. Paths are relative to this skill's folder. Several files are in Arabic.

| Task | Read |
|---|---|
| Plumbing / firefighting design checklist (tanks, booster, PRV, drainage, manholes, sprinklers, FHC, fire pumps, ZCVA) | `references/plumbing/01_plumbing_and_firefighting_takeoff.md` |
| HVAC and ventilation takeoff (ducts, units, copper piping) | `references/hvac/01_hvac_and_ventilation_takeoff.md` |
| Power feed to AC units, pumps and motors (isolators, feeder interface with electrical) | `references/hvac_power/01_ac_and_hvac_power.md`, `02_hvac_and_motors_power_takeoff.md` |
| MEP takeoff method, fittings from pipe lengths, 5-tab BOQ, estimator rules, rate analysis | `references/quantity_takeoff/00_qto_skills_overview.md`, then `01`–`05` as needed |
| Headless CAD, DXF/DWG batch reading, CAD MCP bridge, block intelligence | `references/cad_automation/README.md`, then `01`–`04` |
| Rules and constants as JSON (plumbing, HVAC, firefighting, QTO, cost engineering, drafting) | `references/heuristics/mep_design_heuristics.json` (search for the key you need) |
| ezdxf / AutoCAD COM / openpyxl tricks | `references/heuristics/cad_scripting_tricks.json` |

Some QTO files mention electrical takeoff files; those were removed and are not needed.

## Tools

- `scripts/cable_sizer.py`: feeder cable size and voltage drop for a pump or motor load (IEC 60364). Example: `python scripts/cable_sizer.py --load 18.5 --voltage 400 --pf 0.85 --length 65 --system 3ph`. Its breaker suggestion can be a non-standard rating (e.g. 35 A); round to a standard IEC rating and leave final feeder sizing to the electrical engineer.
- `scripts/dwg_headless_batch.py`: batch DXF inspection (needs `pip install ezdxf`).
- `templates/mep_standard_boq_template.xlsx`: plumbing BOQ (Executive Summary, Space Breakdown, Fixtures Specs, Piping Networks, Fittings & Supports), prices in $. Copy it into the project before editing; never edit it in place.
