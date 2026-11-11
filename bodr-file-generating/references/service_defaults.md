# Service Defaults Per Space Type

For each classified space type, propose this set of services. Present as a checkbox
list and let the user tick/untick.

## Services Definitions

| Service | What it means in the report |
|---|---|
| **Fire (Sprinkler)** | Space gets pendent sprinklers (NFPA 13, Light Hazard typically) |
| **Fire (Aerosol)** | Special-hazard fixed aerosol suppression (NFPA 2010) — replaces sprinkler in IT/Electrical |
| **HVAC Cooling** | Space gets cooling — VRF indoor unit or Split unit |
| **Fresh Air** | Conditioned outdoor air supplied via central AHU |
| **Exhaust** | Mechanical exhaust (toilets, kitchens, IT/Electrical) |
| **Plumbing** | Space contains plumbing fixtures (WC, basin, sink, etc.) |

## Defaults by Space Type

| Space Type | Fire (Sprinkler) | Fire (Aerosol) | HVAC | Fresh Air | Exhaust | Plumbing |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Classroom** | ✅ | — | ✅ | ✅ | — | — |
| **Office** | ✅ | — | ✅ | ✅ | — | — |
| **Corridor** | ✅ | — | ✅ | — | — | — |
| **Toilet** | ✅ | — | ✅ | — | ✅ | ✅ |
| **Kitchen** | ✅ | — | ✅ | ✅ | ✅ | ✅ |
| **Storage** | ✅ | — | — | — | — | — |
| **Electrical Room** | — | ✅ | ✅ (Split) | — | ✅ | — |
| **IT/Server Room** | — | ✅ | ✅ (Split) | — | ✅ | — |
| **Mechanical Room** | ✅ | — | — | — | ✅ | optional |
| **Gym** | ✅ | — | ✅ | ✅ | — | — |
| **Indoor Play Area** | ✅ | — | ✅ | ✅ | — | — |
| **Library** | ✅ | — | ✅ | ✅ | — | — |
| **Reception/Entrance** | ✅ | — | ✅ | ✅ | — | — |
| **Meeting/Staff Room** | ✅ | — | ✅ | ✅ | — | — |
| **Clinic** | ✅ | — | ✅ | ✅ | — | ✅ |
| **Dining** | ✅ | — | ✅ | ✅ | ✅ | — |
| **Parking** | ✅ (special) | — | — | — | ✅ | — |

## Special Cases

### IT & Electrical Rooms (Aerosol path)
These rooms get Aerosol suppression *instead of* water sprinklers. The report uses
NFPA 2010 and adds a paragraph to the Hazard Classification section explaining the
choice (see `references/notes_library.md` → "Aerosol Suppression Note").

Also: they get **2 Split units each** in HVAC (not one VRF indoor unit), with a
footnote in the cooling load table.

### Parking
Different sprinkler hazard class (Ordinary or higher per NFPA 13). Flag this to the
user — ask if it's enclosed parking, basement, or open-air. Skip the auto-suggestion
and ask for guidance.

### Mechanical Rooms
Plumbing service is *optional* — only tick it if the space has floor drains or
equipment drainage piping. Confirm with the user.

## Confirmation UI

Present the proposed defaults clearly so the user can scan-and-confirm:

```
Classroom (1) — proposed services:
☑ Fire (Sprinkler)
☑ HVAC Cooling
☑ Fresh Air
☐ Exhaust
☐ Plumbing

تبي تعدل؟ (نعم / لا / تخطى)
```

If the user says "لا" or "تخطى", lock in the defaults and move on.
If "نعم", ask which ones to add/remove.

## Bulk confirmation

For many spaces, show a single combined table and ask "أي حاجة تختلف؟":

```
| Space | Fire | Aerosol | HVAC | Fresh | Exhaust | Plumbing |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Classroom (1) | ✓ | — | ✓ | ✓ | — | — |
| Toilet (1) | ✓ | — | ✓ | — | ✓ | ✓ |
| IT Room | — | ✓ | ✓ Split | — | ✓ | — |
| Storage | ✓ | — | — | — | — | — |
```

User scans, then types exceptions only: "IT Room — add Exhaust to default already
on, looks right; Storage — actually it needs HVAC too".
