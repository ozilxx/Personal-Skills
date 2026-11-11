---
name: mep-pump-calcs
description: Water supply pump calculations in short professional Excel sheets - lifting / transfer pump (ground tank to roof tanks) and booster pump (roof tanks to the building, flow from WSFU by IPC Appendix E, head from the critical path), with flow, head, velocity, shaft power and the next standard motor. Use when the designer asks for حساب الطلمبات / lifting pump / transfer pump / booster pump / pump head or flow / motor kW.
---

# Pump calculations (lifting + booster)

Proven on the Rehabilitation Center hospital (Lifting R4 100 m3/h 5 bar 30 kW; Booster R3 115 m3/h 2.2 bar 15 kW, 2026-11-05).
Reply in Egyptian Arabic, keep English technical terms, short.

## Standing rules
- Codes: IPC + the Egyptian code only; anything else needs the designer's approval.
- Each pump = its OWN short workbook, ONE table (the designer asked: "split them, keep it short, not many tables").
- Never write "user" in a sheet: a number the designer fixed reads "Design basis" / "Design load". Assumptions yellow, no reference.
- A number the designer imposes (e.g. "the pump is 5 bar") is entered as an input and the sheet shows what it implies
  (e.g. friction allowance = TDH - static - residual). If our own calculation gives a different value, TELL the designer once in
  the chat (e.g. "calculated on Ø200 it needs only 2.6 bar"), then issue it as they say. Never silently change their number.
- Never overwrite: new revision file each time. Recalc with Excel COM in its own instance (never close the designer's Excel).

## Lifting pump (ground tank -> roof tanks)
- Q = roof tanks volume / filling time (ask both; Rehab 200 m3 / 2 h).
- Pipe: ask material + size (Rehab Ø200; HDPE asked SDR/PN). Velocity check <= 2.0 m/s.
- Head = static lift + friction (Hazen-Williams C=150 PPR, + fittings) + residual at the tank inlet; or the designer's fixed bar.
- 1 duty + 1 standby.

## Booster pump (roof tanks -> building)
- Flow: total WSFU -> IPC Table E103.3(3), flush-tank column, interpolated (the formula is in the sheet). If the water heater is
  fed through the booster, add its hot WSFU to the FLOW only; the head is on the cold critical path (state it in the note).
- Head = critical-path friction (straight, Hazen-Williams) x 1.3 for fittings + pressure at the critical fixture (IPC Table 604.3,
  e.g. WC flush tank 20 psi) + pump-room losses (straight m + sum K) + level difference (outlet level - tank water level, often negative on the top floor).
- Check the lowest outlet: static + pump head < 80 psi, else a PRV (IPC 604.8).
- Ask for: the critical fixture, the roof/tank levels from the section, the pump-room layout (headers, valves).

## How to build
1. Copy an example from `examples/` (`lifting_rehab.json`, `booster_rehab.json`) and edit the rows: `[key, label, value, unit, note, format, kind]`.
   Formulas use `{key}`; value `"MOTOR"` = next standard motor >= 1.15 x row `P`.
2. `python scripts/build_pump.py <input.json> "<out dir>/Lifting Pump Calculation - <project> R1.xlsx"`
3. Recalc with Excel COM, read back the key cells (flow, head, bar, motor), report them in one line each.

## Report
Per pump: Q m3/h, head m / bar, motor kW, velocity, and any difference between the designer's number and the calculation. File paths.
