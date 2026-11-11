# Python toolkit — C:\Users\Mohamed El GMAL\Desktop\Rehabilitation center_ Water Supply-FINAL\FINAL AI\Water-Routing-Kit

(The old path Desktop\Water-Routing-Kit no longer exists — the kit moved with the project.)
Python 3.12 + ezdxf (1.4.x), numpy, scipy, matplotlib. Full guide: the kit's README.md.
`reference_rehab_center/` is a complete, working job (reproduces "Rehabilitation Center-Second Floor - WATER v5";
run `qa.py` there after any kit change — it must still print 598 fixtures, 0 unreached, hot-left 0, emit issues []).
`samples/` holds the routed Ground Floor DXF = default fitting/block library and style sample.
`projects/` holds real jobs: `rehab_first_floor/` (a floor that is a shifted copy of another), `review/` (the
review/patch pipeline below).
45-degree elbows (45 / fjkj) are supported: ports in ports.json, `net.emit()` places them on 135-degree bends.

## Start a new building
1. Make a work folder in the session scratchpad (or `Water-Routing-Kit/projects/<name>/` if the user wants it kept).
   Copy the GENERIC modules below into it. Never edit the kit copies in place; improve the kit only deliberately
   and re-run the reference job's `qa.py` to prove it still reproduces v5.
2. If the user has a new sample: `extract_ports.py <sample.dxf>` → ports.json, `extract_style.py <sample.dxf>
   style.json` → spacing, B.V, text. Update SPEC/BLOCK in fittings.py for the new block names (confirm meanings).
3. Write the building-specific parts (survey, grid, skeleton, build order) — small, using the generic modules.
4. Run with `python -E -s -X utf8 script.py` from the work folder. Run snippets via stdin with `-I` and
   `sys.path.insert(0, os.getcwd())`.

## GENERIC — reuse as-is
| module | does |
|---|---|
| `net.py` | pipe network graph (nodes: drop, dropturn, wc_tee, wc_end, riser...; edges with `inwall`/`sub`/`main` flags) and `emit()` → pipe polylines trimmed at fitting ports, fitting/valve inserts, B.V symbols + text |
| `fittings.py` | place sample blocks by canonical ports (`solve`, `place_by_port`), B.V bowtie geometry |
| `extract_ports.py`, `extract_style.py` | learn ports / style from the sample DXF |
| `walls.py`, `geom.py` | wall-pair detection (incl. large-radius arcs) → walls.npz; `crossings`, `nearest_wall` |
| `wallface.py` | real wall face behind a fixture (WC tank ≠ wall) |
| `design.py` (generic part) | `bathroom_typical` (back-to-back bathroom template), `fix_overlaps`, `fix_crosses`, `prune`, `fix_stubs`, `assign_bvs`, `DROP_D`/`WC_D` constants |
| `generic.py` | generic wet-room router for any fixture set (entry from nearest sub-main, orthogonal tree, perpendicular approach) — its local axes come from `polar.O`; replace with the new building's grid |
| `plotlib.py`, `preview.py`, `closeup.py`, `render.py` | fast previews and close-ups with the REAL block geometry (set env `ROUTING_SAMPLE_DXF` for another sample) |
| `build.py` | write the NEW DXF: import blocks/layers/text style from the sample, re-emit the user's mains split at tees |
| `qa.py` | connectivity, fixture coverage, B.V, hot-left, emit issues, block counts |

Outside the kit: `~/.claude/skills/water-routing/drc.py` = generic semantic DRC (no ports.json, no block names;
fittings = inserts on the pipe layers, connection by geometry or inside the fitting outline). Use it on any job;
`dxfgraph.py` stays the rehab-specific riser-reachability check.

## ADAPT per building (the rehab versions are examples to copy the pattern from)
| module | what is specific |
|---|---|
| `survey.py` | name of the arch block (`2nd`), fixture signatures (circle radii) → use block names or learn from one example |
| `survey5.py`, `add_basins.py` | grouping fixtures into rooms; basin signature r=0.014 |
| `polar.py` | building grid: centre O of the concentric walls → for orthogonal buildings use the dominant wall angle |
| `design.py` (`load_user_mains`, `arc_pts`, `offset_ray_point`, `hit_main`) | reading the user's mains (sf_user_pipes.json) + polar helpers |
| `zone_center.py`, `zone_wings.py`, `wing_groups.py` | sub-mains for this hospital's corridors → replace by the user's drawn skeleton (layer e.g. GUIDE-SUB) offset into C/H |
| `build_all.py` | build order: mains → sub-mains → typical rooms → generic leftovers → fix passes → B.V |

Superseded experiments (ignore): survey2/3/4.py, polarplot.py (diagnostic only).

## Review / patch pipeline — `projects/review/` (templates; floor windows and paths are rehab-specific)
| step | script | does |
|---|---|---|
| cache | `cache_combined.py`, `cache_dxf.py`, `cache_geom.py` | the user's combined file + my delivered files → pickles (marks, pipes, inserts, lines, texts, block geometry) |
| diff | `diff.py`, `diff_by_mark.py`, `user_rooms.py` | what the user removed/added per floor, mapped to my rooms → which rooms they edited (frozen) |
| checks | `checks.py`, `room_issues.py` | C/H crossing at fixtures, S-doglegs, B.V on one service / on a drop leg — on my floors and on theirs |
| missing | `newfix.py`, `missing_overview.py` | fixture records for symbol shapes the survey missed |
| re-route | `pair_router.py`, `build_v3.py`, `run_v2.py` | rebuild my floor exactly as delivered, cut out each target room, re-route it with the pair router (one take-off, parallel C/H lanes, hot-left order, B.V pair), keep it only if not worse |
| patch | `compose.py` | F = user file − (old − new) + (new − old); removals must be found unchanged in their file, else conflict |
| hot-left | `swap.py` | swap C/H of a fixture's feed on their own geometry (take-off tees move across the parent pair) |
| hand fixes | `fixes.py` | `crossover()` (45° X on the lanes), `crossover_upstream()` (X on the parent pipes), small drafting fixes; plans may `unadd` pipes an earlier patch drew |
| QA | `dxfgraph.py`, `final_qa.py` | DXF-level graph: valves reached from risers, dangling ends, C-H links, before vs after |
| images | `show.py`, `tri_render.py`, `patch_render.py`, `overview_changes.py` | your-version/after, delivered/user/new, floor overviews of all changes |
| write | `write_v2.py <out.dxf>` | user's file + all plans → NEW file, audit |
Order: run_v2.py f2|f1 → compose.plan → swap.py → fixes.py → final_qa.py → write_v2.py.

## Data files a job produces
arch_cache.npz (lines/circles/arcs), walls.npz, survey.json, bathrooms.json (rooms + fixtures with wall_foot,
wall_n, wall_u, wall_dist), ports.json, style.json, <user pipes>.json, out_all.pkl (emit result), block_segs.pkl.
