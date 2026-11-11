---
name: mep-boiler-load
description: Domestic hot water heater (boiler / calorifier) load and storage for a building from its fixture count - ASHRAE / ASPE "Hot-Water Demand per Fixture" method (probable demand, storage, heater output kW, gas input), plus hot water circulation losses and pool heat exchangers when present, as a tidy Excel report. Use when the designer asks for أحمال السخان / boiler load / water heater sizing / hot water storage / DHW kW.
---

# Water heater (boiler) load

Proven on the Rehabilitation Center hospital (Boiler Load Calculation - FINAL0.20 R14: output about 1,468 kW, storage 15.7 m3,
inlet 15 C, gas, efficiency 0.80, 3 pools on heat exchangers + circulation loss). Reply in Egyptian Arabic, technical terms in English.

## Standing rules
- IPC has no heater sizing method. The method below (ASHRAE HVAC Applications "Service Water Heating" / ASPE PEDH Vol. 2
  "Hot-Water Demand per Fixture") was APPROVED by the designer for Rehab. On a new project confirm the method and the
  building-type column BEFORE calculating; never pick a column or another method silently.
- Pools: only by the designer's own pool sheets method (Egyptian Code 301 Part 3) - ask for those sheets.
- Never write "user" in the report: "Design basis". Assumptions yellow, no reference. New revision file each time.

## Inputs to collect (ask once)
1. Hot fixtures counted from the drawing (hot valves), per kind and private / public (Rehab: 1st + 2nd floors private, GF + B public;
   janitor sink = lavatory; shattaf no hot). Split per heater line if there are several lines.
2. Building-type column (Rehab: Hospital) -> gph per fixture, demand factor, storage capacity factor.
   Hospital column used: lavatory private 2, public 6, shower 75, kitchen sink 20, service sink 20 gph; demand 0.25; storage 0.60.
3. Storage temperature 60 C (IPC 501.6 limit, the table is at 140 F); cold inlet winter design (Rehab 15 C).
4. Heater type and efficiency (gas non-condensing 0.80 taken low; yellow assumption).
5. Circulation loss of the supply + return pipes (from the return calculation, kW) if a return exists.
6. Pools / other heat loads, if any.

## Calculation
- Possible max demand = sum(fixtures x gph). Probable demand (= recovery) = possible x demand factor.
- Storage = probable demand x storage capacity factor (net; nominal tank per supplier's usable fraction).
- DHW output kW = probable demand (kg/s) x Cp x (T storage - T inlet); check in US units: gph x 8.33 x dT(F) / 3412.
- Pools: heat-up q1 = rho Cp V dT / t, surface loss q2 = U A dT x factor (per the pool sheets); the boiler carries q2 with the DHW,
  the heat-up qt once at night is a check.
- BOILER OUTPUT = DHW + pools q2 + circulation loss. GAS INPUT = output / efficiency.

## Workbook layout
Sheets: **Boiler Load** (numbered sections stacked, short reference keys [1]..[n] listed at the bottom, A4), **Inputs**
(blue = edit, yellow = assumption, the whole workbook follows), **Pools** (one column per pool) when there are pools.
All results are formulas. Recalc with Excel COM in its own instance.

## Reference code (Rehab)
`reference/build_boiler_r13.py` builds the report (sections, Inputs, Pools); `reference/boiler_split.py` counts hot fixtures per
heater line from the surveyed network. Both are project-specific (kit, handles, the pool sheets): read for the layout and the
formulas, rewrite the inputs. Note: the R13 script's reference texts still say "user" - R14 removed that; do the same.

## Report
Output kW, gas input kW, storage m3, the fixture count it rests on, assumptions, file path - a few lines.
