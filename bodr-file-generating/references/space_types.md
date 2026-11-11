# Space Type Auto-Detection

When the user gives a space name in Phase 2, auto-classify it by looking for these
keywords (case-insensitive). Always **confirm with the user** even if the auto-detect
is confident, so they catch mis-classifications.

## Auto-detection Rules

Match in this order (first match wins):

| If name contains | Classify as | Notes |
|---|---|---|
| `wc`, `toilet`, `bathroom`, `restroom`, `حمام` | **Toilet** | Plumbing fixtures inside |
| `kitchen`, `kitchenette`, `pantry`, `مطبخ` | **Kitchen** | Sink + exhaust |
| `electrical room`, `elec. room`, `mdb`, `lv room`, `panel room` | **Electrical Room** | Aerosol suppression, Split AC, Exhaust |
| `it room`, `it`, `server`, `data`, `comm` (when standalone) | **IT/Server Room** | Aerosol suppression, Split AC, Exhaust |
| `mechanical room`, `mech room`, `pump room`, `plant room` | **Mechanical Room** | Drainage, Exhaust |
| `classroom`, `class`, `lecture` | **Classroom** | Standard occupied space |
| `office`, `admin`, `staff` (standalone, not "staff toilet") | **Office** | Standard occupied space |
| `corridor`, `passage`, `hallway`, `lobby` | **Corridor** | Fire + HVAC only |
| `storage`, `store`, `warehouse`, `stockroom` | **Storage** | Fire only (typically) |
| `gym`, `fitness`, `sport`, `multipurpose` | **Gym** | Standard occupied with HVAC |
| `play`, `playroom`, `indoor play` | **Indoor Play Area** | Standard occupied with HVAC |
| `library`, `reading room`, `study` | **Library** | Standard occupied with HVAC |
| `reception`, `entrance`, `lobby`, `foyer` | **Reception/Entrance** | High occupancy, large fresh air |
| `teacher room`, `meeting`, `conference`, `staff room` | **Meeting/Staff Room** | Standard occupied with HVAC |
| `clinic`, `medical`, `nurse`, `infirmary` | **Clinic** | Standard occupied with HVAC + Plumbing |
| `dining`, `cafeteria`, `lunch room` | **Dining** | High occupancy with HVAC + Exhaust |
| `parking`, `garage` | **Parking** | Different fire requirements; flag for special handling |

## When Auto-detect Fails

If no keyword matches, present a numbered list of options to the user:

```
لم أتمكن من تصنيف "[space name]" تلقائياً. أي نوع هو؟
1. Classroom-type (occupied space, standard HVAC)
2. Office-type
3. Storage/Utility
4. Toilet/Wet area
5. Special hazard (IT/Electrical)
6. Other (specify)
```

## When Two Categories Could Match

If the name is ambiguous (e.g., "Staff Toilet" could be either Toilet or Office), prefer
the more specific match (Toilet wins because it has fixtures). If the user wants the
other classification, they can override.

## Confirmation phrasing

Use a one-line confirmation to keep things flowing:

> "Classroom (1) — أصنفه كـ Classroom. تمام؟"

If correct, single tap. If not, the user types the correction.

## Bulk space entry

When the user pastes a list, auto-classify all of them and present a single table for
bulk confirmation rather than asking one by one:

```
| Space | Area (m²) | Auto Type | Confirm? |
|---|---|---|---|
| Classroom (1) | 39.8 | Classroom | ✓ |
| Office (1) | 8.5 | Office | ✓ |
| WC Female | 12.0 | Toilet | ✓ |
| Mystery Room | 6.0 | ??? | ASK |
```

Only ask for the ones that didn't auto-classify (the ??? rows).
