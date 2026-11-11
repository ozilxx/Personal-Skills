# Intake interview — ask BEFORE drawing anything

Goal: after this interview I can describe the job back in one table and the user says "yes, exactly".
Ask in batches (AskUserQuestion ≤4 per call, recommended option first). Skip what the files already answer
(say what you found instead of asking). Every "I don't know" from the user on a rule → note it and propose the
code clause; never fill it silently.

## A. Files and samples (always first)
1. Which file(s) and which floor(s)? DWG or DXF? (DWG → ask them to SAVEAS DXF, or convert if a tool exists.)
2. **Is there a routed sample?** — another floor of this project, a previous similar project, the office standard,
   a typical-bathroom enlarged detail, a riser/isometric diagram, a PDF/photo/markup. "Use the same as the sample"
   is the strongest instruction you can get — ask for it explicitly.
3. If a sample exists: which parts must be copied exactly (fittings, valves, B.V symbol, text, layers, colors)?
   Anything in the sample they do NOT want repeated?
4. Is the architectural plan exploded or with real blocks? Can they get the version with fixture blocks
   (un-exploded)? If not: ask them to point at one example of each fixture type.
5. Output name/format; keep the originals untouched (default: new "<name> - WATER vN.dxf").

## B. Project
6. Building type and occupancy (hospital / hotel / residential / office / school / mosque / mall...). Special areas?
   (ICU, OR, dialysis, labs, kitchens, laundry, ablution, pools.)
7. Design codes to follow (e.g. IPC + Egyptian code only? UPC? local authority?). "If a rule isn't in these —
   should I ask you each time?" (default yes).
8. Floor height / ceiling void available? Any beams/zones where pipes cannot pass?

## C. Systems in scope
9. Which services: cold (CWS), hot (HWS), hot return (HWR), treated/RO water, flushing water, irrigation, fire?
10. Pipe sizing in this drawing? (yes/no; if yes: method — WSFU IPC App. E, velocity limits, material.)
11. Material/jointing only if it changes the symbols (PPR, copper, PEX...).

## D. Supply concept
12. Cold source: roof tank down-feed / booster up-feed / city pressure? Hot source: central boiler/calorifier
    (up-feed?) / local heaters per unit / solar?
13. Riser locations — marked on the plan? (ask them to mark with circles on a GUIDE layer if not.) Shafts shared by
    C and H? Parallel?
14. Mains/sub-mains — will they draw the mains / a single-line skeleton of sub-mains (fastest, most reliable), or
    should I propose them for approval? Which corridors are allowed? Forbidden zones (electrical rooms, stairs,
    lifts, OR, MRI, server rooms, kitchens' hoods...)?
15. Valves on risers / floor take-offs? (IPC 606.1 puts riser valves at the down-feed top / up-feed base.)

## E. Distribution rules
16. Where do pipes run: ceiling then drop in-wall (default) / floor / slab? Exposed anywhere?
17. Branch per room with its own isolation valve (B.V)? Where exactly (just inside the room wall? in the corridor?)
18. Grouping: adjacent fixtures share one drop + in-wall header? Max in-wall size before splitting (e.g. 32 mm)?
19. C/H spacing in the ceiling (default 0.20 m)? Hot on the left (IPC 607.4) — always?

## F. Fixtures (make a table of every fixture type found and ask for each)
20. For each type: supply points (C / C+H), valve type (angle valve, stop valve, mixer), mounting wall.
    - WC: flush tank or flush valve? Bidet/shattaf? Valves on which side (default: seated user's right)?
    - Lavatory, sink, shower mixer, bathtub, urinal, hand-wash basin, kitchen sink, dishwasher, washing machine,
      ablution taps, drinking fountain, mop sink, hose bibb, local water heater (feeds hot downstream?).
21. Fixtures that need NO water in this drawing (floor drains, decorative, future)?
22. Unclear rooms (nurse station, pantry, utility, staff WC, janitor) — confirm each with an image.
22b. Show an image of EVERY distinct fixture-like symbol shape found (incl. small/odd ones: rounded-rect lavatory,
    square janitor/mop sink, tiny hand-wash circles) and ask which fixture each is. Missing a shape = dozens of
    unconnected fixtures.
22c. If the same fixture appears drawn twice (two symbols a few cm apart) — one fixture or two?

## G. Drawing conventions (only what the sample doesn't answer)
23. Layers/colors for each service, text style/height, B.V symbol and label, fitting symbols vs plain lines,
    symbol scale. Show legend → confirm.

## H. Process
24. Approval gates OK? (survey → skeleton → typical room → zones → QA). Preferred image style (close-ups?).
25. Anything from previous projects they always correct? (check memory + `lessons.md` first and ask "still valid?")
26. If two rules collide (hot-left vs no crossing, B.V position vs short branch...): which wins? Default from the last
    job: hot-left always, 45° cross-over when needed — confirm.

## I. Review round (when the user sends back a marked-up drawing)
27. Which file is the base now (their reviewed file)? Which floors to work on, which to ignore?
28. What do the mark layers mean (default: EDITED = fixed by them / circle without change = fix for me;
    MISSING = not routed)? Fix only the marked spots, or also the same mistake elsewhere (default: everywhere,
    with before/after images)?
29. Output: one new combined file or one file per floor? (last job: one combined "… - WATER v2.dxf")

## Restate before starting
One table: services, sources, risers, mains/sub-mains source, fixture connections, rules + code refs, symbols,
output name, open questions. Get an explicit yes.
