---
name: water-routing
description: Single-line plumbing water supply routing (cold/hot, optional return) drawn into a building DXF/DWG floor plan - any building type (hospital, hotel, residential, office, school). Use when the user asks to route / draw / design water supply piping, CWS/HWS, risers to fixtures, "routing single line", or to continue/fix/review such a drawing (including a drawing the user marked up with EDITED / MISSING circles). Runs an intake interview, learns the office style from a routed sample, routes with approval gates and images, QA-checks, and writes a NEW versioned DXF.
---

# Water supply routing (single line) — any building

The user is an MEP plumbing designer (Egyptian Arabic + English technical terms; may type Arabic on an English
keyboard layout — decode it, e.g. "OGHW KT`" = "خلاص نفذ"). Reply in their language.

## Non-negotiables (learned the hard way — never skip)
1. **Understand before drawing.** Never draw "blind". Run the intake interview (`questions.md`) and the file
   survey first. Restate your understanding back in a short table and get a yes.
2. **Ask for samples.** Always ask: is there a routed sample (another floor, a previous project, the office
   standard sheet, a typical-bathroom detail, a riser diagram, a photo/PDF/markup)? A sample beats any rule I know.
   Extract the style and fitting legend from it and show the legend back for confirmation (the user corrects
   meanings — e.g. "elbow down + in-wall elbow" vs "corner tee + down").
3. **Rules only from the codes the user names** (e.g. IPC + Egyptian code). If a decision is not in those codes or
   in the user's own instructions → **ask, never improvise**. Cite clause numbers in the rules sheet.
4. **Realistic, never random lines**: parallel/perpendicular to the building's walls (detect the building grid —
   orthogonal, rotated, or polar/curved), C/H parallel at constant spacing, square tees, no crossings of the same
   service, no pipes over forbidden rooms, one fitting per junction, no overlapping fittings.
5. **Approval gates with images**: survey overview → sub-main skeleton → ONE typical room close-up → zone by zone →
   odd rooms one by one → QA. When in doubt: send an image (SendUserFile) and ask.
6. **Originals are never modified.** Output = new file "<original name> - WATER vN.dxf". Delete older versions
   only when the user says so.
7. Report QA numbers honestly (connected fixtures, B.V count, violations, what is NOT verified).
8. **Two of the user's rules can collide** (e.g. hot-left vs no crossing). Never pick one silently: show a sketch of
   the options and ask. Their answer becomes a convention (record it in memory and `conventions.md`).
9. **Respect the user's edits.** When they send back a corrected drawing, their version is the base: patch around
   it, never redraw over it.

## Workflow
0. **Intake** — `questions.md`. Use AskUserQuestion in batches of ≤4, most important first; free text for the rest.
   Record answers in project memory (decisions + why).
1. **File survey** (`toolkit.md` §Survey): units (INSUNITS often lies — check real dimensions: doors ≈0.9 m),
   exploded vs block arch, layer inventory, the user's markers (risers, mains, sub-main skeleton), fixture
   detection (block names if not exploded; else geometric signatures learned from ONE example the user points at).
   Detect the building grid. Deliver: overview image with numbered rooms + fixture table + list of unknowns.
2. **Sample analysis** (`toolkit.md` §Sample): fitting blocks + canonical ports, C/H spacing, B.V symbol/text,
   valve offsets, layers, text style. Show the legend table → confirm meanings.
3. **Rules sheet** (`conventions.md`): defaults from the last approved job, each with code reference or "user
   decision". Confirm "same as last time?" and list anything new for this building type.
4. **Skeleton**: risers → mains → sub-mains. Prefer the user's drawn skeleton (layer like GUIDE-SUB); otherwise
   propose one along corridors and get approval. Image → approval.
5. **Typical room**: route one typical bathroom/wet room completely (branch + B.V + drops + in-wall headers +
   valves). Close-up images with the real fitting geometry → approval. This fixes the convention for all rooms.
6. **All rooms**: repeat the approved pattern per room using each room's real walls (not copy-paste); rooms that do
   not match go to the generic router and are shown to the user.
7. **QA** (`qa-checklist.md`) + overlap scan + semantic DRC (`drc.py`, new errors vs the user's file = 0) +
   close-ups of the worst spots. Fix, re-run.
8. **Deliver**: write the DXF (blocks/layers/styles imported from the sample), `ezdxf` audit = 0 errors, before/after
   images, short summary with numbers and open items. Update memory.

## Review mode — the user sends back a drawing with corrections (EDITED / MISSING marks)
R1. Read the marks: circles on layer EDITED (they fixed it; an EDITED circle with no drawing change = "fix this for
    me") and MISSING (fixtures not routed). Count them per floor and say so.
R2. Diff my delivered drawing vs theirs per floor (`toolkit.md` §Review). For each EDITED circle: my version next to
    theirs (3-panel image: delivered / theirs / proposed). Write down the lesson behind each correction.
R3. Turn the lessons into checks and run them on EVERY room (the same mistake sits in rooms they did not circle).
    Find every symbol of the MISSING kind on the floor (marked or not). Ask once, in one batch, about anything
    unclear (with images): rule collisions, circles with no change, how many unmarked cases to fix, output file.
R4. Fix as a patch on THEIR file: re-route only target rooms (rooms they edited are frozen), add the missing
    fixtures, apply hand fixes; keep every one of their edits. Conflicts are reported, never forced.
R5. Full QA on the composed drawing (`qa-checklist.md` incl. the DXF-level graph QA, `drc.py --baseline <their
    file>` and the global hot-left scan),
    close-ups of every change type, overview images per floor (grey = theirs, colour = changes).
R6. Write a NEW file (their file + patch), audit 0, send the images + numbers, ask them to review in AutoCAD.
    Record the outcome and the new lessons in memory and in this skill (`lessons.md`, `conventions.md`).

## Reference files (read when you reach that step)
- `questions.md` — the full intake interview (what to ask, why, and which sample to request).
- `conventions.md` — default design conventions + fitting placement geometry from the approved job.
- `qa-checklist.md` — automatic checks and visual checks before delivering.
- `lessons.md` — mistakes already made and corrected by the user; read before routing.
- `drc.py` — standalone semantic DRC for any single-line pipe DXF (`python -I drc.py -h`); usage in `qa-checklist.md` §12.
- `toolkit.md` — the Python kit (…\FINAL AI\Water-Routing-Kit): what is generic, what to adapt, how to run, and the
  review/patch pipeline.
