# Default conventions (from the approved Rehabilitation Center job, 2026-10) — confirm per project

These are DEFAULTS. Before using them on a new building, ask "same conventions as last time?" and show this list.
Each rule: source in brackets. "User" = the user's decision (not a code rule).

## Supply & distribution
- CWS blue on layer `cws`, HWS red on layer `hws` (sample). Single line.
- Pipes run in the ceiling; drops to fixtures in-wall. [User]
- Adjacent fixtures share one drop + in-wall header; split into more drops if the in-wall pipe would exceed
  32 mm (check with WSFU, IPC Appendix E). [User + IPC E103.3]
- One take-off per room: ONE branch per bathroom/room, a simple tree from that take-off. [User]
- B.V (isolation valve) on BOTH C and H of every room branch, side by side at the same station, near the take-off:
  0.15 m inside the first wall the branch crosses (else 0.40 m from the take-off). Never on a drop leg, never
  crowding a fixture valve (≥ 0.25 m from a drop). A short tee-off from a neighbour's branch needs no own B.V
  (the parent branch's B.V serves it). [User review 2026-10-20]
- Nearby single fixtures (basins) tee off the nearest existing branch — no bundles of parallel branches running
  side by side across a room. [User review]
- No dead legs: a main/sub-main ends at its last take-off (the last tee becomes an elbow). [User review]
- Shut-off at every fixture supply (angle valves). [IPC 606.2]
- Hot on the left facing the fixture — ALWAYS. [IPC 607.4; user 2026-10-20: never swap to hot-right to avoid a
  crossing]. Avoid the crossing by choosing the C/H tee order at the take-off; when the two lines still arrive in
  the wrong order, use a 45-degree cross-over (see below). [User 2026-10-21, option 1]
- C and H keep their side along the whole branch; no C/H crossing near a fixture and no S-dogleg (two elbows
  5–20 cm apart) in front of a drop — a simple L into each drop. [User review]
- Riser valves at down-feed top / up-feed base, not at each floor take-off (unless the user wants). [IPC 606.1]
- C/H run parallel at 0.20 m in sub-mains/branches (measure from the sample — it wins).
- Lines follow the building grid (orthogonal / rotated / polar arcs + radials). Tees square, no crosses
  (offset two tees instead), no same-service crossings, minimal crossings of the other service.
- No routing through stairs, lifts, electrical rooms (IBC 1023.5, ASME A17.1 §2.8, NEC 110.26(E) — reference only).
- No HW return / no sizes unless asked.

## Fixture connection geometry (user-confirmed — the most corrected part)
- **Every fitting fully inside the wall; every angle valve's inlet ON the wall face line** (the wall's first line
  lies between the valve and the fitting). Valve points straight out of the wall toward its fixture,
  perpendicular to the wall — never lying along the wall.
- Drop (elbow-down) node 0.03 m behind the wall face → its back reaches the wall centre line, so back-to-back
  fixtures on a 0.12 m wall get their fittings back to back inside the wall without overlapping.
- WC (flush tank): ceiling → elbow down + in-wall elbow (one fitting, "dropturn") → in-wall tee → in-wall elbow;
  tee/elbow branch toward the room, carrying the two WC valves (tank + shattaf), 0.05 m behind the REAL wall face
  with a short nipple out to the valve on the face. Valves on the seated user's RIGHT, ~0.25 m and ~0.35 m from
  the tank centre. Cold only.
- Lavatory / basin / shower mixer: C and H drops ±0.075 m from the fixture centre along the wall, hot on the left.
- A fixture fed from the other side of a wall (e.g. patient-room basin fed from the bathroom): cross the wall in the
  ceiling, turn in the fixture's room and come back perpendicular to the fixture wall — arrive from the fixture
  side, like the lavatory.
- Transitions ceiling→wall (sample legend): fixture right under the drop → elbow down; line continues + branch down
  → tee with branch down; drop then turn in-wall in another direction → elbow down + in-wall elbow (NOT corner tee
  + down); drop then continue in-wall straight → drop-straight fitting. A pipe that runs PARALLEL to the fixture
  wall into its drop uses drop + in-wall straight (90x90 / dsvhie). [User review]
- Lavatory symbols come in several shapes — all are LAV (C+H): the standard lavatory, the small rounded-rect
  lavatory (circle r 0.010 + rounded corners), the square janitor / mop sink (two concentric circles + 0.44/0.60 m
  squares). Connect EVERY lavatory symbol, marked or not. [User 2026-10-20]

## Hot-left cross-over (when the C and H lines reach the fixture in the wrong order)
- The two parallel lines swap places with two 45-degree elbows each (blocks 45 / fjkj): one C/H crossing, away from
  the fixture. The drops and valves change service so the hot valve ends on the left.
- Put the X on the lanes into the fixture: the elbow nearest the drop ≥ 0.21 m from the drop node (clear of the
  angle valve), the along-length of the X = the lane spacing (45°), ≥ 0.04 m from the upstream fitting.
- If the lanes are too short or carry the B.V: put the X on the two parallel parent pipes before the elbows, and
  everything after it (elbows, lanes, B.V, drops, valves) changes service. Back-to-back fixtures fed from opposite
  sides are independent — check each one's own feed before deciding.
- Show the user a sketch first if the X is new to them (they understood a simple 3-panel sketch: now / X / leave).

## Fitting legend method
Fittings come from the sample's blocks. For each block: name, meaning, service, canonical ports (position +
direction), mirror (xscale −1) usage, layer. Placement: world = insert + R(rot)·S(xscale)·(centre + local).
Show the legend table to the user and get each meaning confirmed. Rehab-center legend (for reference):
tee fofeol/hot T · elbow 90 fdkfv/dwef · elbow 45 45/fjkj (ports: socket outer faces, 135° apart; measured from the
4 real uses in the combined file) · elbow down dfedf/hot90u · tee+down 262/dvnek (the user also uses it as a plan
tee feeding an in-wall header between two lavatories) ·
down+in-wall elbow jfei,efi/ffef · down+straight 90x90/dsvhie · angle valve a.v/a.vh (layer MG01$0$BHC-PL-DR-W-PIPE)
· WC valves BFDHF/ffnwfn · risers dfwf/Hot Water Riser · B.V = 4-line bowtie on the pipe layer + text "B.V" h 0.05.
