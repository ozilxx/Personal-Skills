# Document Structure & Styling Guide

This is the authoritative spec for the .docx output. It documents the structure,
section ordering, and exact styling to apply when generating the file with
`python-docx`.

The Word file is built **programmatically** (not from an existing template). This
prevents any data leakage from old projects.

---

## Top-Level Document Structure

The document is ONE Word file containing three discipline reports back-to-back,
separated by hard page breaks. Page numbering is continuous across the whole document.

```
[Cover Page — Fire]
[Revision History — Fire]
[1. Scope of Work]
[1.1 Governing Codes & Standards]
[2. Occupancy & Hazard Classification]
  [2.1 Occupancy Type]
  [2.2 Hazard Classification]
[3. Sprinkler System — Hydraulic Design]
  [3.1 System Type]
  [3.2 Design Parameters]
  [3.3 Sprinkler Head Count]
[4. Design Flow Rate & Fire Storage Tank]
  [4.1 Total Design Flow Rate]
  [4.2 Fire Storage Tank Volume]
[5. Fire Hose Cabinets (FHC)]
[6. Portable Fire Extinguishers]   ← only if extinguishers in scope
[7. Pump Room]
[8. Design Summary]
[PAGE BREAK]
[Cover Page — HVAC]
[Revision History — HVAC]
[1. Scope of Work]
[1.1 Governing Codes & Standards]
[2. System Selection]
  [2.1 Selected System: VRF / Chilled Water / Split]
  [2.2 System Configuration]
[3. Cooling Load Estimation]
  [3.1 Methodology]
  [3.2 Design Assumptions]
  [3.3 Zone-by-Zone Cooling Load]
[4. Air Distribution Strategy]
  [4.1 Ventilation Philosophy]
  [4.2 Air Path Description]
  [4.3 VRF Indoor Unit Integration]   ← only if VRF
[5. Equipment Placement & Coordination]
  [5.1 VRF Outdoor Units (ODU)]
  [5.2 Fresh Air AHU]
  [5.3 Mechanical Room]
[6. Design Summary]
[PAGE BREAK]
[Cover Page — Plumbing]
[Revision History — Plumbing]
[1. Scope of Work]
[1.1 Governing Codes & Standards]
[2. Sanitary Fixture Schedule]
  [2.1 Fixture Inventory]
[3. Water Demand Calculation]
  [3.1 Fixture Units (FU)]
  [3.2 Design Flow Rates]
  [3.3 Daily Water Consumption]
[4. Water Storage Tank]
  [4.1 Tank Sizing]
  [4.2 Tank Location & Coordination]
[5. Sanitary Drainage System]
  [5.1 Drainage Fixture Units (DFU)]
  [5.2 Main Drain Pipe Size]
[6. Equipment Locations & Coordination]
[7. Design Summary]
```

---

## Discipline Color Palette

Each discipline has its own accent color used in:
- Heading 1 bottom border
- Heading 2 text color
- Table header rows
- Code-quote left border

| Discipline | Heading Border / Table Header | Heading 2 Text | Dark Variant |
|---|---|---|---|
| Fire | `#2E75B6` (blue) | `#1F4E79` | — |
| HVAC | `#2E7D32` (green) | `#2E7D32` | `#1E4620` (TOTAL row) |
| Plumbing | `#1F4E79` (navy) | `#1F4E79` | — |

---

## Heading Styles

### Heading 1 (Section titles like "3. Sprinkler System — Hydraulic Design")
- Font: default (Calibri Bold)
- Size: 16 pt (default Word Heading 1)
- Color: `#1F4E79` (dark navy) for ALL disciplines
- Bottom border: 1pt solid, color matches discipline accent
- Space before: 12pt
- Space after: 6pt

### Heading 2 (Subsection titles like "3.1 System Type")
- Font: default Bold
- Size: 13 pt
- Color: matches discipline accent (Fire: #2E75B6, HVAC: #2E7D32, Plumbing: #1F4E79)
- Space before: 8pt
- Space after: 4pt

### Heading on Cover Page (Discipline Title)
- "First: FIRE PROTECTION SYSTEM DESIGN REPORT"
- Font: Calibri Bold, 28pt, color `#1F4E79`
- Centered
- "Concept Stage" subtitle: 22pt, centered, same color
- "[Project Name]" subtitle: 18pt, centered, `#2E75B6`

For "Second:" (HVAC) and "Third:" (Plumbing), same styling.

---

## Body Text

- Font: Calibri 11pt
- Color: `#000000`
- Line spacing: 1.15 (Word default)
- Space after paragraph: 6pt
- Justification: Left

---

## Code-Quote Blocks (Italic gray quote of NFPA / ASHRAE / SBC)

These appear under most subsections.

- **Indent**: left = 720 twips (0.5")
- **Left border**: 12 twips (1.5pt) solid, color = discipline accent
- **Border spacing**: 8 twips
- **Font**: italic
- **Size**: 18 half-points (9pt)
- **Color**: `#555555` (gray)
- **Space before**: 60 twips (3pt)
- **Space after**: 60 twips (3pt)

```xml
<w:p>
  <w:pPr>
    <w:pBdr>
      <w:left w:val="single" w:sz="12" w:space="8" w:color="2E75B6"/>
    </w:pBdr>
    <w:spacing w:before="60" w:after="60"/>
    <w:ind w:left="720"/>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:i/><w:iCs/>
      <w:color w:val="555555"/>
      <w:sz w:val="18"/>
      <w:szCs w:val="18"/>
    </w:rPr>
    <w:t>NFPA 13 (2025), Section 3.3 (Definitions) — ...</w:t>
  </w:r>
</w:p>
```

---

## Cover-page Metadata Table

A 2-column simple table at the top of each cover page:

| Document Type | Basis of Design Report (BODR) — [Discipline] |
| Discipline | [Fire Fighting (FF) / Mechanical (HVAC) / Plumbing (PL)] |
| LOD | Concept Design |
| Governing Codes | [pipe-separated string from `codes_by_country.md`] |
| Date | [DD Month YYYY] |

Styling:
- Column 1: width 2400 dxa, bold black
- Column 2: width 3600 dxa, regular black
- Border: 1pt solid `#AAAAAA` all sides
- Cell padding: 80 twips top/bottom, 120 twips left/right
- White background

---

## Revision History Table

Always exactly one row at Concept Stage (R00 - Initial Issue):

| Rev. | Date | Prepared By | Description |
|---|---|---|---|
| R00 | [date dd/mm/yyyy] | MEP Engineer | Initial Issue — [Discipline] Design |

Styling:
- Header row: bold, white text on discipline accent color background
- Data row: white background, black text
- Border: 1pt solid `#AAAAAA`

---

## Data Tables (Cooling Loads, Fixtures, Design Summary, etc.)

### Header Row
- Background: discipline accent color (Fire `#2E75B6`, HVAC `#1E4620` dark green, Plumbing `#1F4E79`)
- Text: white, bold
- Cell padding: 100 twips top/bottom, 120 twips left/right
- Vertical alignment: center
- Horizontal alignment: center

### Data Rows
- Alternating: white `#FFFFFF` and `#F5F5F5`
- Text: black `#000000`, regular
- Cell padding: 30–80 twips top/bottom, 120 twips left/right
- Vertical alignment: center
- First column (zone/parameter): left-aligned
- Numeric columns: center-aligned
- Bold values in the second column for emphasis (e.g., "4.0", "Light Hazard")

### TOTAL Row
- Background: discipline accent dark variant (HVAC: `#1E4620`)
- Text: white, bold
- Same cell padding as data rows

### Borders
- All cells: 1pt solid `#AAAAAA`

### Compact Data Tables (e.g., HVAC Cooling Load Table)
For tables with many rows (>20), reduce padding to fit on one page:
- Row height: 120 twips
- Cell padding top/bottom: 30 twips
- Font size: 18 (9pt) for cell content

---

## Notes Below Tables

Format:
- Italic
- Color: `#555555` (gray)
- Size: 18 half-points (9pt)
- Leading character: "— " (em-dash + space)
- Space before: 80 twips
- Space after: 80 twips

Use these for HAP variance, IT/Electrical Split footnote, etc. See `notes_library.md`.

---

## Headers and Footers

### Top Header (every page)
Two-column header:
- Left: "MEP BODR | [Project Name] | [Country Code]"
- Right: OSOOL + SHEC logos (small, ~30mm wide combined)

Font: Calibri 10pt, color `#555555`

### Bottom Footer (every page)
- Right-aligned page number
- Above the number: horizontal line, 1pt, color `#2E75B6` (Fire), green for HVAC, navy for Plumbing

---

## Page Setup

- Page size: A4 (8.27" × 11.69")
- Margins: 1" top/bottom, 1" left/right (Word default)
- Orientation: Portrait

---

## Python-docx Generation Notes

Use `python-docx` (already available in the environment). Key functions:

```python
from docx import Document
from docx.shared import Pt, RGBColor, Cm, Twips
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
# ... build sections
# Save using the file name & location the user chose in the Phase 6 Save As step
doc.save(chosen_path)  # e.g. '/mnt/user-data/outputs/BODR_[name]_R00.docx'
```

For complex styling (borders, shading, etc.) that python-docx doesn't expose directly,
fall back to manipulating the OOXML via `OxmlElement` and `qn`. The example file
`assets/example_completed_report.docx` shows the working XML if needed as reference
for any tricky formatting (styling ONLY — its code citations are outdated; see
`assets/README.md`).

### Helper functions to write (as part of the generation script)

- `add_cover_page(doc, discipline_data)`
- `add_revision_history(doc, discipline)`
- `add_heading_1(doc, text, discipline)` — applies bottom border
- `add_heading_2(doc, text, discipline)`
- `add_code_quote(doc, text, discipline)` — italic gray with left border
- `add_data_table(doc, headers, rows, discipline, total_row=None)`
- `add_note(doc, text)` — italic gray with em-dash
- `add_page_break(doc)`

---

## Section-by-Section Content Templates

For exact text content of each subsection, refer to:
- The existing example .docx in `assets/` — **for tone, phrasing, formality
  level, and visual styling ONLY. Do NOT copy code quotes or section numbers
  from it: the example predates the citation corrections and contains outdated
  /incorrect code references.**
- `notes_library.md` for pre-written paragraphs and the **verified** code
  citations — this file is the ONLY source of code quotes
- `default_values.md` for numerical defaults

The skill should generate **fresh content** for each project (e.g., references to
the user's actual project name, country, codes), but reuse:
- All NFPA / ASHRAE / SBC code citations verbatim from `notes_library.md` —
  never edit, extend, or paraphrase them into different section numbers
- The HAP variance note verbatim
- The Aerosol suppression note verbatim
- The upright sprinklers note verbatim
- All formula explanations and methodology paragraphs (these are generic technical
  language and don't change project-to-project)
