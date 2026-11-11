# Lessons — corrections the user already made (do not repeat them)

## Drawing / design
- "Corner tee + down" is wrong for a drop that turns in-wall → it is elbow down + in-wall elbow (one fitting).
- WC valves go on the seated user's right beside the tank, not centred.
- Fittings must be INSIDE the wall; valves must not lie along the wall (rejected) — they point out of the wall at
  the fixture, inlet on the wall face.
- Keep the WC pattern from the sample (tee + elbow, both valves pointing at the WC); do not "simplify" it.
- A basin fed through a wall must be approached from the basin side, like the lavatory (not mirrored).
- Back-to-back fixtures: fittings back to back inside the wall, valves pulled out to the wall line.
- C and H rows in front of a fixture must not overlap — separate pull-out distances.
- Don't forget small fixtures (clinical hand-wash basins ~ tiny circle symbols) — scan for every water symbol and
  show the fixture table early.

## From the user's EDITED / MISSING review of two delivered floors (2026-10-20/21)
- The generic router made: C/H crossings at the fixture, S-doglegs in front of drops, B.V on one service only or
  sitting on the drop leg, long branches bundled beside other branches, dead-leg main ends. All were corrected by
  the user → now rules in `conventions.md`. Run the drawing-level checks (`qa-checklist.md`) for them on EVERY room,
  not only the ones a user circled — the same mistake was found in many un-circled rooms.
- Missed fixtures: 2 lavatory symbol shapes were never detected (small rounded-rect lavatory, square janitor sink)
  → ~35 lavatories per floor unconnected. Before routing, list every distinct fixture-like symbol and ask.
- I once "fixed" a crossing by putting hot on the right; the user rejected it: hot-left always, use the cross-over.
- My own route put a hot elbow ON a WC shattaf valve (a ceiling run hugging the WC wall). Check fitting-on-valve
  overlaps of different services, not only same-service ones.
- When a review question is not understood ("مش فاهمك وضح اكتر"), answer with a simple sketch (3 panels: now /
  option 1 / option 2, coloured lines, C/H dots) — that worked immediately.

## Reviewing the user's edited drawing (patch mode)
- The user reviews in ONE combined file with all floors and marks: circles on layer EDITED (= they fixed it, or a
  circle with no drawing change = "fix this for me") and MISSING (= not routed). Read both layers first.
- Diff my delivered entities vs their file (per floor, in combined coordinates — floors are shifted copies) to learn
  exactly what they changed; summarise the lessons back before fixing anything.
- Never overwrite their edits: patch = delete only entities of mine that are still unchanged + add new ones;
  a removed entity not found unchanged = conflict → report, never force. Rooms they edited are frozen
  (no take-off from their pipes, no change near their geometry).
- Their drawing can have drafting slips: a pipe drawn as LINE instead of polyline, a B.V bowtie drawn inside a
  polyline, a pipe running 4 cm into a moved bowtie, a pipe segment missing after an edit. Fix them, report them.
- A checker can be wrong about their deliberate choices (e.g. 262/dvnek used as a plan tee for an in-wall header)
  — look at the image before calling it a mistake.
- Long sessions get interrupted: keep the pipeline as scripts + pickles in the project folder and record the
  status in memory, so a new session can resume from the files (it did).

## File traps
- INSUNITS may say inches while geometry is metres — check real dimensions.
- Arch may be one exploded block; curved walls are ARCs with huge radii (sample their points; don't skip them).
- Block geometry can sit at ~4e8 offsets → translate before rendering (matplotlib precision).
- The surveyed "wall" behind a WC is often the BACK OF THE FLUSH TANK (3–4 cm proud of the wall). Measure the real
  wall face = nearest long (≥0.6 m) parallel line behind it.
- Fixtures can be drawn twice in the arch (two symbols 1–6 cm apart) → doubled drops/valves. Detect and ASK.
- The user's own riser blocks may be inserted twice — report, don't change.
- Arabic text in old files may be garbled (font encoding) — don't rely on room names; ask.

## Process
- Room grouping by flood-fill / line of sight failed on this kind of plan; grouping fixtures by shared room
  (no wall between) + bowl/tank direction for WCs worked.
- Generic router edge cases: lanes landing on existing junctions (shift laterally), half-built branches (validate
  all lanes before creating anything), ceiling runs passing 1–2 cm from a drop (shift the run onto the drop).
- Run scripts with `python -E -s -X utf8 script.py` (script dir on sys.path); stdin snippets with `-I` need
  `sys.path.insert(0, os.getcwd())`. PowerShell string-replace edits on .py files broke newlines — use the Edit tool.
- Keep the generator scripts in a persistent folder (the Water-Routing-Kit, see `toolkit.md`), not only the session
  scratchpad. The kit lives with the project: `Desktop\Rehabilitation center_ Water Supply-FINAL\FINAL AI\Water-Routing-Kit`.
