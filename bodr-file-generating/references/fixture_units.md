# Fixture Unit Values — SBC 701 (2024) / IPC 2021 Appendix E, with UPC 2024 cross-reference

These are the values to multiply by fixture counts to get totals for sizing.

**Primary basis (KSA): SBC 701 (2024), which adopts the IPC 2021 Appendix E
fixture-unit method.** All values below are verified against the published
tables. Where the UPC governs (e.g., UAE), see the UPC notes at the bottom.

## Water Supply Fixture Units (WSFU) — SBC 701 / IPC Table E103.3(2)

Values are the **total (hot + cold) load**; "Public" applies to schools,
daycares, offices, and other non-private occupancies — use Public for these
projects.

| Fixture | Public WSFU | Private WSFU |
|---|---|---|
| Water Closet (flushometer valve) | 10.0 | 6.0 |
| Water Closet (flush tank) | 5.0 | 2.2 |
| Urinal (1" flushometer valve) | 10.0 | — |
| Urinal (¾" flushometer valve) | 5.0 | — |
| Urinal (flush tank) | 3.0 | — |
| Lavatory / Washbasin | 2.0 | 0.7 |
| Kitchen Sink (hotel/restaurant/commercial) | 4.0 | 1.4 (domestic) |
| Bathtub | 4.0 | 1.4 |
| Shower (per head) | 4.0 | 1.4 |
| Service Sink / Mop Basin (offices etc.) | 3.0 | — |
| Drinking Fountain (3/8" valve) | 0.25 | — |

For Daycare / Office / Educational projects, **use these Public defaults**:
- WC: flushometer valve → 10 WSFU (flush tank → 5 WSFU — ask which type!)
- Washbasin / Lavatory: 2 WSFU
- Kitchen Sink: 4 WSFU (commercial) / 1.4 WSFU (domestic-type pantry)
- Urinal (if present): 5 WSFU (¾" flush valve) or 3 WSFU (flush tank)

**Important:** the WC type (flushometer valve vs flush tank) changes BOTH the
WSFU value AND which Hunter demand curve applies below. Always ask the user
which WC type the project uses.

## Drainage Fixture Units (DFU) — SBC 701 / IPC Table 709.1

| Fixture | DFU per unit |
|---|---|
| Water Closet (public, 1.6 gpf / 6 LPF) | 4 |
| Water Closet (public, > 1.6 gpf) | 6 |
| Urinal | 4 |
| Washbasin / Lavatory | 1 |
| Kitchen Sink (domestic) | 2 |
| Kitchen Sink (commercial) | 2 (with food grinder/dishwasher per code) |
| Bathtub / Shower | 2 |
| Service Sink | 2 |
| Floor Drain (2") | 2 |
| Drinking Fountain | 0.5 |

## Hunter's Curve — Design Flow from WSFU
### SBC 701 / IPC Table E103.3(3) (values cross-checked with NSPC Table B.5.4)

Two curves — pick the one matching the predominant WC type:

| WSFU | GPM (flush tank WCs) | GPM (flushometer valve WCs) |
|---|---|---|
| 5 | 4.5 | 22 |
| 10 | 8 | 27 |
| 20 | 14 | 35 |
| 30 | 20 | 41 |
| 40 | 25 | 47 |
| 50 | 29 | 51 |
| 60 | 33 | 55 |
| 80 | 39 | 62 |
| 100 | 44 | 68 |
| 120 | 49 | 74 |
| 140 | 53 | 78 |
| 160 | 57 | 83 |
| 180 | 61 | 87 |
| 200 | 65 | 91 |
| 250 | 75 | 100 |
| 300 | 85 | 110 |
| 400 | 105 | 125 |
| 500 | 125 | 140 |

For WSFU between table rows, interpolate linearly.
For WSFU > 500, read the governing table directly (SBC 701 Appendix E,
Table E103.3(3)) — flag to user.

(1 GPM = 0.0631 L/s — convert as needed for the report.)

## Building Drain Size — SBC 701 / IPC Table 710.1(1)

Maximum DFU connected to the building drain, by size and slope:

| Pipe size | Max DFU @ 1% (1/8"/ft) | Max DFU @ 2% (1/4"/ft) |
|---|---|---|
| 80 mm (3")* | 36 | 42 |
| 100 mm (4") | 180 | 216 |
| 125 mm (5") | 390 | 480 |
| 150 mm (6") | 700 | 840 |

*3" building drains also carry a limit on the number of water closets — check
the table footnotes in the code before using 3".

**Default for typical Daycare / Small Office** (≤ 180 DFU):
→ **100 mm (4 inch) building drain** at **1% (1/8 in./ft) min slope**
(compliant per SBC 701 Table 704.1 — see below)

## Minimum Slopes — SBC 701 / IPC Table 704.1

| Pipe diameter | Min slope |
|---|---|
| 65 mm (2½") and smaller | 1/4 in./ft (2%) |
| 80–150 mm (3"–6") | 1/8 in./ft (1%) |
| 200 mm (8") and larger | 1/16 in./ft (0.5%) |

Standard text for the report (cites only verified sections):

> All horizontal drainage piping within the facility shall be installed in
> uniform alignment at a constant minimum slope in accordance with SBC 701
> (2024) Table 704.1: piping 2½ inches (65 mm) and smaller at not less than
> 1/4 inch per foot (2%), and piping 3 inches to 6 inches (80–150 mm) at not
> less than 1/8 inch per foot (1%). Drainage piping shall not be reduced in
> size in the direction of flow (SBC 701, Section 704.2), and the building
> drain shall be sized on the basis of the total connected drainage fixture
> units in accordance with Table 710.1(1).

**UPC note (where UPC governs, e.g., UAE):** UPC 2024 §708.1 requires 1/4
in./ft (2%) for all horizontal drainage piping; 1/8 in./ft (1%) is permitted
only for piping 4 inches and larger and only where first approved by the AHJ.
Do not cite the SBC/IPC slope table on a UPC project.

## Daily Water Consumption Rates (Per-Capita)

**These are design values from engineering practice — they are NOT code-table
values. Never attribute them to SBC 701 / IPC / UPC.** Confirm with the local
water authority; present them in the report as the design basis (see the
"Plumbing — Daily Demand" note in `notes_library.md`).

| Occupant type | L/person/day (design value) |
|---|---|
| Children (Daycare/School) | 50 |
| Students (Higher Ed) | 75 |
| Staff/Teachers/Admin | 100 |
| Office workers | 50 |
| Healthcare patients | 250 |
| Hospital staff | 150 |
| Residential occupants | 200 |
| Restaurant patrons | 30 (per meal) |
| Hotel guests | 250 |
