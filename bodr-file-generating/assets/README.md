# Assets

## example_completed_report.docx

This is a fully completed MEP Design Report for a Daycare facility in KSA, used as a
**reference for the look-and-feel** the skill should match when generating new reports.

**The skill does NOT use this file as a template directly.** Reports are generated
from scratch using python-docx, following the spec in `references/document_structure.md`.

The reason: starting from a real .docx template risks leaking data from the example
project into a new project (old space names, old TR values, etc.). Generating from
scratch is safer.

Use this file as a **visual / structural reference** when:
- Confirming the layout matches the user's expectations
- Verifying table styling, color palette, header design

⚠️ **Do NOT copy code quotes or code section numbers from this example.** It
predates the citation corrections and contains outdated/incorrect code
references (e.g., "SBC 801 Sec. 9.7.x", "NFPA 13 Table 11.2.3.1.1", "UPC
Table 7-5" — all wrong). The ONLY source for code citations is
`references/notes_library.md`, where every entry has been verified against the
published codes (SBC 2024 series, NFPA 13-2025, NFPA 14-2024, NFPA 20-2025,
NFPA 10-2026, NFPA 2010-2025, ASHRAE 62.1/90.1-2025, UPC 2024).

The skill generation script should produce output that looks substantially identical
to this example, but with new project data.
