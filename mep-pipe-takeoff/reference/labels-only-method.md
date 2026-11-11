# Pipe take-off handoff: Rehabilitation Center water supply

You are continuing work for an MEP plumbing designer. Reply in Egyptian Arabic and keep English technical terms.

**Task:** make a pipe take-off (diameters and lengths) in Excel for the DXF the designer gives you. Do not change the drawing.

The method below produced the take-off of `REHAB 5-11-2026.dxf`. The new file may differ, so check its layers and coordinates first and tell the designer about anything that does not match.

## The drawing

- Units are metres (the DXF header may say otherwise; trust the coordinates).
- Single-line water supply, PPR pipe. Cold = PN16, hot = PN20. Sizes in use: Ø25, 32, 40, 50, 63, 75, 90, 110, 160, 200.
- There is no Ø125 on the market: any Ø125 counts as Ø160.
- The whole building is in one model space, each floor in its own Y band (check these on the new file):

| Floor | Y range |
|---|---|
| Roof | y >= 1965 |
| 2nd floor | 1820 to 1965 |
| 1st floor | 1610 to 1755 |
| Ground floor | 1395 to 1560 |
| Basement | 1180 to 1350 |

- Enlarged details, when present, sit at x >= 1160. They are drawn x4, so never count them.
- The architecture is one INSERT on layer `arch`.

## Layers

| Layer | Content | Count it? |
|---|---|---|
| `cws` | Cold water pipes (LINE, LWPOLYLINE, ARC) | Yes |
| `hws` | Hot water pipes | Yes |
| `TEXT` | Size labels and riser tags (MULTILEADER) | Source of sizes |
| `OLD-SIZE-LABELS` | Old labels, off | No, ignore |
| `PL-W-CW`, `PL-OVER PIPE`, `M-POOL-DRAIN-NEW` | Swimming pool pipes, design still open | No, report separately |

- Look for a hot water return layer (magenta, label text `H.W.R`, for example `HWS-RETURN`). `REHAB 5-11-2026.dxf` had none. If the new file has one, count it as its own column and tell the designer.
- Report any other layer that looks like pipe instead of guessing.

## Labels

- Size label: MULTILEADER on layer `TEXT`, two lines, for example `%%C32mm C.W.P` / `H/L`. `H.W.P` = hot, `H/L` or `L/L` = level. Roof labels have one line.
- Clean the text before parsing: remove `\\[^;]*;` and `{ }`, then match `%%C\s*(\d+)\s*mm\s*(C\.W\.P|H\.W\.P)`.
- In ezdxf: `e.context.mtext.default_content` is the text; the arrow tip is `e.context.leaders[i].lines[j].vertices[0]`.
- Riser tags look like `%%C160mm CWR-01\PF/A\PT/B` (`CWR` cold, `HWR` hot, `F/A` from above, `T/B` to below, `F/B` from below, `T/A` to above).

## Method

1. **Read the pipes.** Flatten each `cws` / `hws` entity with `ezdxf.path.make_path(e).flattening(0.01)` and sum its length.
2. **Drop what is not pipe.** Skip pieces of 0.043 m and 0.079 m on the upper floors: they are the two-line valve symbols (about 164 m in total on the last file). Skip exact duplicates drawn on top of each other.
3. **Give each piece a size.**
   - A label's arrow tip within 0.05 m of a same-service pipe gives that piece its size.
   - One label covers a whole run of constant size, so carry the size along connected pieces of the same service (ends within 0.03 m) until another label is met. Check tees: a branch may be smaller than the main.
   - Pipes of the other service can cross without connecting. A hot pipe passing through a cold tee is not a connection.
   - Anything left goes on a separate yellow row, "Size not found". Never guess it into a size.
4. **Add the risers** from the tags. They are vertical, so they are not in the plan lengths. Each tag gives the size of the segment arriving at its floor.
   - Levels from the section: basement -3.00, GF +1.20, 1st +5.40, 2nd +9.60, roof +13.70. Segment lengths: 4.2 m between floors, 4.1 m roof to 2nd.
5. **Do not add** waste, fittings or the drops from ceiling to fixture (the plan does not hold them). State this in the notes.

## Last results, to compare with

From `REHAB 5-11-2026.dxf`. A big difference on the new file needs an explanation.

| Size | Cold (m) | Hot (m) | Total (m) |
|---|---|---|---|
| Ø25 | 4,427 | 4,152 | 8,579 |
| Ø32 | 474 | 505 | 979 |
| Ø40 | 785 | 1,008 | 1,792 |
| Ø50 | 776 | 551 | 1,327 |
| Ø63 | 341 | 183 | 524 |
| Ø75 | 134 | 68 | 202 |
| Ø90 | 6 | 50 | 57 |
| Ø110 | 232 | 226 | 458 |
| Ø160 | 142 | - | 142 |
| Ø200 | 34 | - | 34 |
| **Total** | **7,351** | **6,744** | **14,094** |

Plus 58.9 m "Size not found" (41.4 cold, 17.5 hot). Risers were 79.5 m of the total.

Drawn length before step 2, per floor (cold / hot, m): 2nd 2,296.9 / 2,207.8, 1st 2,353.8 / 2,253.1, GF 1,821.0 / 1,624.9, basement 803.4 / 720.0, roof 160.7 / 0.

The last sizes came from a network model that is not part of this handoff, so step 3 (labels only) may give small differences. On the last file 37 of the labels differed from that model (118 m, mostly on the ground floor and basement), and 29 labels touched no pipe. List both kinds for the designer with their locations.

## Excel format

- Keep it short. Sheets: Summary (size x cold / hot / total), By floor (roof, 2nd, 1st, GF, basement, risers), Risers, Notes.
- Totals are formulas. Blue = input, yellow = assumption or not found.
- Professional wording: never write "user" or "user decision" anywhere. Use "Design basis" or no source.
- Save as a new file; never overwrite the drawing or an earlier sheet.

## Working with this designer

- Ask before anything unclear, and never change a rule silently.
- Report what you checked and what you did not. Say so plainly if a number could not be verified.
- Keep answers short, with few tables.
