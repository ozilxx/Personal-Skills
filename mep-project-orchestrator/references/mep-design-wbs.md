# MEP Design WBS Library

This is the standard task/deliverable library for an MEP **design/consulting** project,
organized by phase and discipline. Use it as a menu: keep only the disciplines and
deliverables present in the confirmed Scope Digest, and scale durations by project size.

## How to use durations
The numbers below are **indicative working-day ranges for a mid-size commercial building
(~5,000–15,000 m²)**. They are estimates to anchor a first pass, not commitments.
Scale them:
- **Small** (fit-out, single floor, < 2,000 m²): roughly ×0.4–0.6
- **Mid** (as above): ×1.0
- **Large / complex** (> 25,000 m², healthcare, data centre, mixed-use): ×1.8–3.0

Always reconcile the total against the client's deadline (work backward from it) and flag
overruns instead of silently compressing.

## Dependency rules of thumb (the logic that drives sequencing)
- Load/demand **calculations** precede equipment **selection**, which precedes **sizing**
  and **layouts**, which precede **schematics/specs**.
- **Coordination / clash** review follows the individual discipline designs in each phase.
- **BOQ & cost** follows the design freeze of the phase it measures.
- **Tender support** follows IFC (Issued-For-Construction) documents.
- Electrical load schedule depends on mechanical & PH equipment loads → mechanical/PH
  preliminary sizing should lead electrical final load schedule by a step.

---

## Phase 1 — Concept Design (typical 5–10 days)
Purpose: establish system strategy and feasibility; no detailed calcs yet.
- **Mechanical/HVAC**: system-options study (central vs. unitary, all-air vs. water),
  preliminary cooling/heating load estimate (rule-of-thumb W/m²), plant space allowances.
- **Electrical**: preliminary maximum-demand estimate (VA/m²), supply strategy (utility
  intake, standby), main plant/riser space allowances.
- **Plumbing/Public Health**: water demand & drainage strategy, tank/pump space, source.
- **Firefighting**: hazard classification, system strategy (sprinkler/standpipe/gas).
- **ELV**: list of required low-current systems and head-end/space strategy.
- **Cross**: concept design report, preliminary plant-room/riser sizing, budget cost band.

## Phase 2 — Schematic Design (SD) (typical 10–20 days)
Purpose: confirm sizing basis and main routes.
- **Mechanical**: block/zonal load calculations, primary equipment provisional selection,
  main duct & pipe routing diagrams, plant-room concept layouts.
- **Electrical**: preliminary load schedule, draft single-line diagram (SLD), transformer/
  genset preliminary sizing, main riser & distribution concept, preliminary lighting
  approach (target lux levels).
- **Plumbing/PH**: fixture-unit demand calcs, cold/hot water & drainage schematics, pump
  & storage preliminary sizing.
- **Firefighting**: preliminary hydraulic basis, pump & tank preliminary sizing, coverage
  layout concept.
- **ELV**: system architecture diagrams (fire alarm, data, CCTV, ACS, BMS).
- **Cross**: SD report, coordinated services strategy, updated cost estimate.

## Phase 3 — Design Development (DD) (typical 15–30 days)
Purpose: lock the engineering — calcs signed off, equipment selected, layouts firmed up.
- **Mechanical**: final cooling/heating load model, ventilation calcs, **equipment
  selection & schedules**, duct sizing, chilled-water/piping sizing & schematics,
  psychrometrics, plant-room layouts.
- **Electrical**: final load schedule & maximum demand, SLD development, cable sizing &
  voltage-drop calcs, short-circuit & discrimination basis, lighting calcs (e.g. Dialux),
  small-power layouts, earthing & lightning-protection design, panel schedules.
- **Plumbing/PH**: final demand & drainage design, pump & booster sizing, hot-water
  generation sizing, layouts.
- **Firefighting**: hydraulic calculations, sprinkler/standpipe design, fire-pump sizing,
  coverage layouts, code-compliance check.
- **ELV**: device layouts & containment, system sizing, head-end design.
- **Cross**: **inter-discipline coordination / clash review**, DD report, specifications
  (outline), updated BOQ & cost estimate.

## Phase 4 — Detailed Design / IFC (typical 15–35 days)
Purpose: production of construction-grade documents.
- **All disciplines**: fully detailed, coordinated IFC drawing sets; final equipment
  schedules; complete technical **specifications**; final calculations packages.
- **Cross**: full services coordination drawings (composite/clash-resolved), authority/
  third-party **compliance submissions**, final BOQ, design basis report, IFC issue
  register.

## Phase 5 — Tender & Bid Support (typical 10–20 days, often calendar-driven)
- Tender documentation & schedules of quantities, technical evaluation criteria.
- Responding to tender queries / RFIs, addenda issuance.
- Bid technical evaluation & comparison, recommendation report.

## Phase 6 — Construction-Stage Services (duration = construction period; effort-based)
- Shop-drawing & material-submittal review, RFI responses, technical queries.
- Site inspections / snagging, testing & commissioning witnessing.
- As-built review, O&M manual review, handover documentation.

---

## Standard cross-cutting deliverables (add to every project as needed)
- Design basis / philosophy report (per phase)
- Inter-discipline coordination & clash review (per phase from SD onward)
- Technical specifications
- BOQ / cost estimate (updated each phase)
- Authority / code-compliance submissions
- Value-engineering review (optional gate after DD)
- QA/QC check & internal design review before each issue

## Quick discipline checklist (so nothing gets dropped)
- **M** — loads, ventilation, equipment schedules, duct/pipe sizing, schematics, layouts, specs
- **E** — load schedule, SLD, cable sizing, SC/discrimination, lighting, small power, earthing/LPS, panels, specs
- **P/PH** — water demand, drainage (fixture units), hot water, pumps, storage, layouts, specs
- **FF** — hazard class, hydraulics, sprinklers/standpipes, fire pump, coverage, code compliance
- **ELV** — fire alarm, data/structured cabling, CCTV, access control, PA, BMS — architecture, layouts, specs
