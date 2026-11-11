# QA before every delivery (report the numbers)

## Automatic (script)
1. Every drop / WC valve end traces back to a riser through the network (count unreached = 0).
2. Every fixture found in the survey is connected with the right services (WC = its valve count, C+H fixtures both).
   Table: needed vs connected per fixture type.
3. One B.V per room branch; none stale/lost after edits.
4. Hot-left check on every C+H pair — from the drawing itself: pair each a.vh with the nearest a.v (< 0.25 m), the
   valve's outward direction gives the wall normal, the user faces the wall, hot must be on their left. 0 allowed.
4b. B.V on BOTH services of every room branch, side by side, near the take-off, none on a drop leg, none within
   0.25 m of a fixture valve.
4c. No C/H crossing within 0.45 m of a fixture, no S-dogleg (two elbows < 0.20 m apart with parallel outer legs)
   near a drop, no dead-leg main ends.
5. Emitter issues = none (no odd angles, no tee that is not square, no degree errors at drops).
6. Overlap scan: fitting centres closer than 4.5 cm, valves closer than 6 cm → list and look at each.
   (Explain residuals: duplicate fixtures in the arch, pass-through drops...)
7. No pipe in forbidden rooms; same-service crossings = 0.
8. In-wall headers within the size limit (WSFU) if the user set one.
9. Output DXF: `doc.audit()` errors = 0; blocks/layers/styles imported; originals untouched.
10. DXF-level graph QA on the final drawing (`dxfgraph.py`): every valve reached from a riser, no dangling pipe
    ends of mine, no C-H link (a cold fitting/valve touching a hot pipe or fitting — e.g. an elbow on a WC valve).
    Compare with the user's file as received: report "newly unreached" (mine, must be 0) separately from
    "still unreached" (theirs → look at each: LINE instead of polyline, a moved bowtie, a missing segment, or a
    deliberate fitting the checker misreads).
11. Every fixture symbol of every known shape is connected (count per shape, marked and unmarked).
12. Semantic DRC — `drc.py` (this skill folder; generic, no block names, read-only) on the final DXF, with the
    user's file as received as `--baseline`:
    `python -I "<skill>/drc.py" out.dxf --layers cws,hws --fit-layers PL-W-VALVE --scale 1 --gap-ok 0.06,0.095
     --baseline theirs.dxf [--spec spec.json] --out drc.json --png drc.png --closeups 8 [--show near_miss]`
    Errors (new must be 0): cross_service_touch (C-H link), same_service_crossing (no fitting at it), near_miss
    (free end ≤ 5 cm from a pipe/fitting), dangling, overlap. Warnings: bare_tee (branch on a run, no tee block),
    zero_length (junk). Accepted and only counted: fixture_stub (≤ 20 cm stub off a valve/drop), bv_gap,
    symbol_strokes (short strokes on a pipe layer that cut a pipe = drawn symbols), other_crossing.
    `--spec` = readback: requested vs drawn (block counts, length per layer, text regex counts, zero-issue types).
    Before trusting the numbers: open 1-2 close-ups per type; a whole class of false hits means a tuning flag
    (`--fit-layers` for loose valve geometry, `--stub-max`, `--gap-ok`, `--scale` when $INSUNITS lies), not a fix.
    Report: new vs old per type, close-ups of every new error. R11 pool drawing (2026-11-03): 0 new errors except
    16 dangling + 8 bare tees on the plain-line pool fill ring = the check works on this office's style.

## Visual (close-up images with the REAL block geometry, not dots)
- The typical room, one WC, one back-to-back pair, one fixture fed through a wall, every generic/odd room,
  the worst 3 spots of the overlap scan, a skeleton overview.
- Check: fittings inside the wall, valves on the wall face pointing at the fixture, no elbow/tee sitting on another
  fitting, lines parallel to walls, B.V just inside the room, text readable and not on top of lines.

## Report to the user
Numbers above, what changed since the last version, what is NOT verified (e.g. not opened in AutoCAD),
anything found in the architecture that looks wrong (duplicate fixtures, missing walls) — as a question.
