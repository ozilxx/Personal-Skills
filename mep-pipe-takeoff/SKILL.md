---
name: mep-pipe-takeoff
description: Pipe take-off (quantity survey of diameters + lengths) of a single-line plumbing water supply drawing (DXF/DWG, cold + hot, PPR/HDPE) into an Excel workbook - horizontal runs per floor and size, real drops to fixtures, risers from riser tags, off-site / lifting lines. Use when the designer asks for حصر المواسير / pipe take-off / pipe quantities / lengths per diameter / BOQ quantities from a water supply drawing.
---

# Pipe take-off from a water supply drawing

Proven on the Rehabilitation Center hospital (REHAB FINAL.dxf, 2026-11-05, 22,468 m, 97% agreement with the drawing's labels).
Reply in Egyptian Arabic, keep English technical terms, short answers, few tables.

## Standing rules (never change silently, ask)
- Codes: IPC + the Egyptian code only. Anything else needs the designer's approval first.
- Never modify the drawing or an earlier workbook: every output is a NEW file / revision (R1, R2 ...). A workbook open in Excel -> save the next revision.
- Never write "user" / "user decision" in a deliverable: use "Design basis" or no source. Assumptions = yellow cells, no reference.
- Market sizes (Egypt PPR): 25, 32, 40, 50, 63, 75, 90, 110, 160, 200. No Ø125 -> count it as Ø160. Ø20 not used (minimum Ø25).
- Cold PPR PN16, hot PPR PN20. A pumped line from a ground tank may be HDPE: ask SDR/PN, do not assume.

## 0. Intake (ask once, in one message)
1. Which file, which layers are cold / hot / return / pool / other (check the layer list yourself first and show it).
2. Floor bands (Y ranges) and where the enlarged details sit (details are drawn x4: NEVER count them).
3. Floor-to-floor height and false-ceiling depth -> drop length (Rehab: floor 4.0 m, false ceiling 0.8 m -> **2.8 m per drop**).
4. Riser length per floor (Rehab: 4 m per floor from the riser tags).
5. What is in / out of this delivery: return, pools, lifting line, off-site line (length?), roof.
Never guess a number from this list; a missing one is a yellow assumption the designer confirmed.

## 1. Method
1. **Read the pipes**: flatten every entity on the pipe layers (`ezdxf.path.make_path(e).flattening(0.01)`), sum lengths per floor band.
   Drop the valve symbol pieces (Rehab: 0.043 m and 0.079 m pieces) and exact duplicates drawn on top of each other.
2. **Size each piece**, best source first:
   - the network model (load -> WSFU -> IPC Appendix E demand -> size at 2.0 m/s, 5% tolerance) when the project has one (Rehab: `Water-Routing-Kit` `netload`);
   - else the drawing's size labels: an MLEADER arrow tip within 0.05 m of a same-service pipe; carry the size along connected same-service pieces (ends within 0.03 m) until another label; a branch at a tee may be smaller; a hot pipe crossing a cold tee is NOT connected.
   - Cross-check model vs labels and report: % agreement, mismatches (location, length), labels touching no pipe.
   - Anything still unsized -> its own yellow row "Size not found" (or "estimated from the nearest pipe", stated with its metres). Never hide it inside a size.
3. **Drops** (vertical, not in the plan): count REAL drops from the network - one where a ceiling pipe goes down to the in-wall level (drop fitting or in-wall run), one for a valve hanging directly on a ceiling pipe; a shattaf shares its WC's drop. Size = the pipe going down. Length = count x drop length. Do NOT use a % allowance (an early 20% / 2.0 m guess was wrong; the real count was right).
4. **Risers**: from the riser tags (e.g. `%%C160mm CWR-01 F/A T/B`): each tag = the segment arriving at its floor x riser length.
5. **Special lines** (lifting from ground tank, off-site): their own rows with their own material (e.g. Ø200 HDPE: roof + GF + riser + off-site).
6. **Sanity check before delivering**: Ø25 per fixture (Rehab ~3.2 m horizontal + drops), totals vs drawn length per floor, every size present on the labels present in the sheet. If a number looks odd, say so plainly and explain it.

## 2. Excel format (keep it short)
- Sheets: **Summary** (size x cold / hot / total, material + PN), **By floor** (roof, floors, risers, no. of drops, drops m, off-site, total), **Notes** (method, what is included / excluded, estimated metres, assumptions).
- Totals are formulas. Blue font = input, yellow fill = assumption / not found. Navy title band, Arial 10, A4 fit to page, no gridlines.
- Excluded and stated in Notes: fittings, waste, wastage allowance (unless asked), return (if out of scope), pools (if on hold).
- Recalculate with Excel COM in its OWN instance (`Dispatch` new Excel, never close the designer's Excel); LibreOffice recalc fails on Windows.

## 3. Reference code (Rehab, adapt - do not run blind)
`reference/` holds the scripts that produced the Rehab take-off. They depend on that project's kit (`netload`, survey pickles, hard-coded roof handles), so read them for the method and rewrite the project-specific parts:
- `takeoff.py` - network sizes vs labels per floor, inheritance of unsized pieces, roof runs.
- `drops.py` - real drop count from the network.
- `assemble.py` - roof by labels + runs, special lines.
- `build.py` - the workbook (Summary / By floor / Notes layout).
- `check25.py` - Ø25 sanity per branch.
- `labels-only-method.md` - the full method when there is NO network model (labels only), with the layer table and the last results to compare with.

## 4. Report to the designer
One short message: total m, cold / hot / special lines, the size table, % agreement with labels, estimated / not-found metres, what is excluded, the file path. Ask about anything not agreed.
