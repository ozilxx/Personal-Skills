---
name: bodr-file-generating
description: >-
  Generates a complete, formal MEP Basis of Design Report — BODR (Word .docx)
  covering Fire Protection, HVAC, and Plumbing & Drainage for building projects
  in KSA / GCC / MENA. Use this skill whenever the user wants to create a BODR,
  a new MEP design report, start a new MEP project report, generate a concept
  stage MEP document, produce a three-discipline (Fire + HVAC + Plumbing) design
  report, or any phrase like "generate BODR", "make me a BODR file", "make me an
  MEP report", "generate MEP design report", "new project report", "اعمل تقرير
  MEP جديد", "ابدأ مشروع جديد", or uploads a project brief / scope and asks for
  the design report. Follows a phased interview (Project Setup → Master Spaces →
  Fire → HVAC → Plumbing → Generate), supports any building type (Daycare,
  Office, Residential, Healthcare, Commercial, Industrial), and auto-loads the
  correct codes based on project country (KSA / UAE / Egypt / Qatar). It is the
  default tool for new MEP BODR / design report generation.
---

# BODR File Generating — MEP Basis of Design Report

This skill builds a fully-formatted Word document MEP Basis of Design Report (BODR)
at Concept Design stage, covering **three disciplines**: Fire Protection, HVAC, and
Plumbing & Drainage.

The skill is **conversational and structured** — it walks the user through a phased
interview (one phase at a time), asking only what's needed and using smart defaults
for the rest. The user is an MEP/BIM engineer who knows the calculations; this skill's
job is to capture their inputs, fill the gaps with sensible defaults, do the arithmetic,
and produce a clean, formal, technical Word file at the end.

## Communication style

- The user is an Arabic-speaking MEP engineer. **Technical terms always in English**
  (system names, code references, parameter names). **Explanations and context in
  Arabic** when the user is conversing in Arabic.
- Be conversational and casual, not stiff. Walk through reasoning, not just conclusions.
- Always offer choices in ambiguous decisions (Always Ask with Choices pattern).
- Never overwhelm with bullet points — prose is fine for short exchanges.

## How calculations work (Hybrid mode)

For every number the report needs, the rule is:
1. If the user provides it, use it directly.
2. If the user doesn't provide it, ask explicitly — don't silently invent numbers.
3. Some derived numbers (totals, fixture unit sums, tank volumes from flow×duration)
   ARE calculated automatically from the user's inputs — those are arithmetic, not
   assumptions, and the user expects them.

**Never** fabricate cooling loads, sprinkler counts, or any design value the user
didn't supply. If something's missing, ask.

---

## The Six Phases

Run them in order. After each phase, show a short summary and ask "موافق؟" before
moving on. The user can jump back to a previous phase any time.

### Phase 1 — Project Setup

Ask these one or two at a time (not all at once), and confirm:

- **Project name** — English + Arabic if applicable
- **Building type** — Daycare / Office / Residential / Healthcare / Commercial /
  Industrial / Mixed-Use / Other (ask)
- **Country** — KSA / UAE / Egypt / Qatar / Other → this auto-selects the governing
  codes (see `references/codes_by_country.md`)
- **City / Location**
- **Date** — default to today
- **Client name** — optional

Then a **Defaults Check** — read aloud the standing defaults and ask if any need to
change for this project:
- Document Type: "Basis of Design Report (BODR)"
- LOD: "Concept Design"
- Prepared By: "MEP Engineer"
- Revision: R00 — Initial Issue
- Header logos: OSOOL / SHEC (the user's standing brand)
- Footer text: "MEP BODR | [Project Name] | [Country Code]"

If the user wants to change a default, capture the new value. Otherwise carry the
defaults forward silently.

**End of Phase 1**: show a 5-line summary and ask to proceed.

### Phase 2 — Master Spaces List

This is the **single source of truth** for spaces across all three disciplines.
The user gives each space once; the skill reuses it everywhere.

For **each space**, capture:
1. **Name** — e.g., "Classroom (1)", "Electrical Room", "Entrance & Reception"
2. **Area** — in m²
3. **Space type classification** — auto-detect from the name (see
   `references/space_types.md`), then **confirm with the user** ("Classroom (1) — هذا
   classroom صح؟"). If the auto-detect is wrong, ask which category it falls under.
4. **Services** — propose defaults based on space type (see
   `references/service_defaults.md`), present them as a checklist, let the user
   tick/untick. Services are:
   - Fire Protection (Sprinklers / FHC)
   - Fire Protection (Aerosol Suppression — for IT/Electrical)
   - HVAC Cooling (VRF / Split / Other)
   - Fresh Air
   - Exhaust
   - Plumbing (the space has plumbing fixtures inside it)

Keep adding spaces until the user says they're done.

**Efficient bulk entry**: if the user pastes a table or a structured list, parse it
directly and present back the parsed table for confirmation rather than asking space
by space. Example accepted formats:

```
Classroom 1 - 39.8
Classroom 2-8 - 29 m²
Office 1: 8.5, Office 2: 9.1, Office 3: 9.7
```

After all spaces are captured, show:
- Total count
- Total area
- A summary table grouped by space type
- Ask "موافق؟" before Phase 3.

### Phase 3 — Fire Protection

Walk through these in order. For each, propose a default and let the user accept
or override:

1. **Hazard Classification** — default: Light Hazard (for Daycare/Office/Educational).
   Confirm or ask for the actual class.
2. **Sprinkler Design Parameters** (NFPA 13):
   - Design Density (gpm/ft²) — default 0.10 for Light
   - Design Area (ft²) — default 1500
   - Coverage area per sprinkler (ft²) — default 225 for Light
   - Calculate Flow per Head: `q = D × A_s`
3. **Sprinkler Count** — calculate min from area÷coverage, then ask: how many heads
   does the user want to apply for the most-remote-area criterion? (typical: 14)
4. **Total Design Flow** — auto-calculate `Q_total = N × q`. Ask for the applied
   pump capacity (typical: round up to standard 500 gpm).
5. **Fire Storage Tank**:
   - Duration (min) — default 60 (conservative; NFPA min is 30 for Light)
   - Tank volume = Q × T (in gallons), convert to m³
6. **Fire Hose Cabinets** — default parameters per SBC 801 §905.5 / NFPA 14 (2024)
   (1½" hose, 30 m length, 9.1 m radius from nozzle, 1200–1500 mm AFF mounting —
   within the 900–1500 mm code range). Confirm.
7. **Aerosol Suppression** — auto-pull the spaces flagged with Aerosol service in
   Phase 2 (typically IT Room, Electrical Room). Confirm the list with the user.
8. **Portable Fire Extinguishers** — NFPA 10 (2026) parameters: ask for any custom
   values, otherwise defaults:
   - Max travel distance (Class A): 22.9 m (75 ft) — Table 6.2.1.1
   - Min Class A rating: 2-A — Table 6.2.1.1
   - Class C coverage: IT & Electrical rooms — §6.4.1
   - Mounting height: 1000–1500 mm AFF (code max: top ≤ 1530 mm — §6.1.3.8)
9. **Pump Room** — location: "To be coordinated with Architectural team" (default,
   unless user has confirmed location)

**End of Phase 3**: show a Design Summary table for Fire and ask "موافق؟"

### Phase 4 — HVAC

Walk through these in order:

1. **System Type** — ask: VRF / Chilled Water / Split / Packaged / Other. Default
   suggestion based on building type and area:
   - Small projects (<1000 m²): VRF
   - Medium (1000–5000 m²): VRF or Chilled Water
   - Large (>5000 m²): Chilled Water
2. **Fresh Air Strategy**:
   - Is there a fresh air system? (Yes/No)
   - If Yes: what's the OA fraction? (default: 20%)
   - Which spaces get fresh air? **Auto-pulled from Phase 2 (spaces with Fresh Air
     service ticked)** — show the list and confirm.
3. **Exhaust Strategy**:
   - Which spaces have exhaust? **Auto-pulled from Phase 2.**
4. **Cooling Load Methodology** — default: Rule of Thumb (Concept stage).
   Mention HAP at detailed design.
5. **Cooling Loads per Space** — for each space that has HVAC service:
   - Ask the user for the **Average Cooling Load (TR)** for that space.
   - If the user prefers to compute by W/m² rule of thumb, offer that option.
   - Sum the total automatically.
6. **Special Cases** — for IT Room and Electrical Room (if present and flagged):
   note that they're served by 2 dedicated Split units each, with the total
   capacity per room shown in the table.
7. **HAP variance note** — always include the standard ±25% variance note
   (formal wording in `references/notes_library.md`).
8. **Equipment Locations**:
   - VRF ODU location: default "Rooftop — TBC with Architectural team"
   - AHU location: default "Rooftop — TBC with Architectural team"
   - Mechanical Room: default "TBC — Architectural coordination required"

**End of Phase 4**: show HVAC Design Summary and ask "موافق؟"

### Phase 5 — Plumbing & Drainage

Walk through these in order:

1. **Fixture Inventory** — for each space that has Plumbing service (auto-pulled
   from Phase 2), ask:
   - How many WCs?
   - How many washbasins?
   - How many urinals? (optional, usually 0 for daycare)
   - How many showers? (optional)
   - How many kitchen sinks? (only for kitchen-type spaces)

   Present a table back to the user when done.
2. **Occupancy**:
   - Children count — default suggestion if Daycare: 10 per classroom
   - Staff count — ask
3. **Per-Capita Consumption Rates** — design values from engineering practice
   (NOT code-table values; presented in the report as the design basis to be
   confirmed with the local water authority):
   - Children: default 50 L/person/day
   - Staff: default 100 L/person/day
4. **Calculations** (auto):
   - Total Daily Demand = sum of (count × rate)
   - WSFU (Water Supply Fixture Units) from `references/fixture_units.md`
     (SBC 701 / IPC Appendix E values — ask whether WCs are flushometer-valve
     or flush-tank type; it changes both the WSFU and the demand curve)
   - DFU (Drainage Fixture Units) from same reference
   - Cold Water Design Flow ≈ Hunter's curve interpolation (use the flush-tank
     or flushometer-valve column matching the WC type)
5. **Water Storage Tank**:
   - Safety Factor — default 1.5 (daily demand + 50% reserve — regional
     municipal practice, not a code clause)
   - Tank volume = Daily Demand × Safety Factor (in m³)
6. **Drainage**:
   - Main building drain size: default 100 mm (4 inch) for typical Light occupancy
   - Slope: default 1% (per SBC 701 Table 704.1 for 3"–6" piping; on UPC
     projects 2% applies unless the AHJ approves 1% for 4"+ — see
     `references/fixture_units.md`)
7. **Equipment locations** — defaults all to "TBC — Architectural coordination"

**End of Phase 5**: show Plumbing Design Summary and ask "موافق؟"

### Phase 6 — Review & Generate

1. Show a **single consolidated summary** of all three disciplines on screen for
   final review.
2. Ask the user: "أي تعديل قبل ما أنشئ الملف؟"
3. **Save As** — once content is confirmed, ask the user how to save the file
   (one quick question, with smart defaults):
   - **File name** — propose `BODR_[ProjectName]_R00.docx`; the user can type a
     different name.
   - **Location** — on claude.ai: `/mnt/user-data/outputs/` (fixed). Running
     locally (Claude Code): propose the project folder or Desktop and let the
     user give any path.
   - **Format** — Word (.docx) always; offer an additional PDF copy. Only
     produce the PDF if a converter is actually available in the environment
     (e.g., `docx2pdf` with MS Word installed, or LibreOffice headless) — if not
     available, say so and deliver the .docx only. Never fail the run over the
     PDF.
4. Generate the Word file using the structure spec (see Generation Process below).
5. Save to the chosen location with the chosen name, then call `present_files`
   (claude.ai) or report the full saved path (local).

---

## Generation Process

The skill builds the .docx programmatically using the `python-docx` library following
the structure documented in `references/document_structure.md`. The file is built
from scratch (no existing template file) to ensure no data leakage between projects.

Key formatting requirements (from `references/document_structure.md`):
- Cover page per discipline with metadata table
- Heading 1 with bottom border (Fire: blue #2E75B6, HVAC: green #2E7D32, Plumbing:
  navy)
- Heading 2 colored to match discipline
- Code-quote blocks: left blue border, italic gray #555555, sz=18 (9pt)
- Data tables: header row with discipline color, alternating white/F5F5F5 data rows,
  AAAAAA cell borders
- Notes below tables: italic, gray, sz=18, with leading "—" em-dash

---

## Reference Files

Load these only when the phase needs them:

- `references/codes_by_country.md` — Country → codes mapping (KSA, UAE, Egypt, Qatar).
  Load in Phase 1 after country is captured.
- `references/space_types.md` — Auto-detection rules for space type from name +
  default categories. Load in Phase 2.
- `references/service_defaults.md` — Smart defaults: which services to propose per
  space type. Load in Phase 2.
- `references/fixture_units.md` — WSFU and DFU values (SBC 701 / IPC Appendix E,
  with UPC 2024 cross-reference) and the verified Hunter's-curve demand table for
  plumbing calculations. Load in Phase 5.
- `references/notes_library.md` — Pre-written formal note paragraphs (HAP variance,
  Aerosol suppression note, Upright sprinklers note, etc.) — copy from here
  verbatim for consistency. Load whenever a note is needed.
- `references/document_structure.md` — Exact XML/python-docx structure for each
  section, including styling, table layouts, and section ordering. Load in Phase 6.
- `references/default_values.md` — Standing numerical defaults (design density 0.10,
  duration 60 min, safety factor 1.5, etc.). Load as needed throughout.

---

## Important rules

- **One phase at a time.** Don't jump ahead. The user should always know what phase
  they're in.
- **Confirm before generating.** Phase 6 confirmation is the safety net — don't skip it.
- **Never invent design values.** If the user didn't give a number, ask.
- **Never invent code citations or code text.** Every code quote, section number,
  table number, and figure number in the document MUST come verbatim from
  `references/notes_library.md` or `references/codes_by_country.md` (all entries
  there are verified against the published codes). Do not write code-sounding
  sentences of your own, do not "remember" section numbers, and do not pad a
  quote with extra sentences. If a citation you need is missing, ask the user or
  write "[section to be confirmed with AHJ]".
- **Cite the governing edition.** Default editions are the latest official ones
  listed in `codes_by_country.md`; if the user's authority enforces an older
  edition, use that edition's year consistently and re-confirm section numbers
  with the user (NFPA renumbered several standards between editions).
- **Design assumptions are never dressed up as code.** Per-capita demand rates,
  the 1.5 tank safety factor, the 20% outdoor-air fraction, and W/m² rules of
  thumb are presented as the design team's basis (em-dash notes), not as code
  requirements.
- **Adapt every report to ITS project — no recycled boilerplate.** All narrative
  paragraphs (Scope of Work, system descriptions, summaries) must be composed
  from THIS project's captured data: its actual name, building type, country,
  spaces, system selections, and calculated numbers. Never reuse the example
  project's sentences with values swapped, and never include systems, spaces,
  or notes that don't apply to this project (e.g., no Aerosol section if no
  IT/Electrical rooms exist; no urinals row if the count is zero; no standpipe
  text in a single-storey building). The ONLY verbatim content is the verified
  citations and standard notes from `notes_library.md`.
- **Reuse Phase 2 spaces in Phases 3–5.** Don't ask the user to re-list spaces.
- **Auto-calculate totals.** Sums, fixture-unit totals, daily demand, tank volumes —
  all derived, never asked.
- **Save As (Phase 6).** The user chooses the file name and location (defaults:
  `BODR_[ProjectName]_R00.docx` in `/mnt/user-data/outputs/` on claude.ai),
  with an optional PDF copy. Then call `present_files` (claude.ai) or report
  the saved path (local).
- **Bilingual labels welcome.** If the user uses Arabic for some space names, keep
  them in Arabic in the document; if mixed, preserve the user's casing and language.
