---
name: "linear-project-dossier"
description: "Build or update a Project Dossier document in Linear for one of Ozil's projects, in the Ozil look (Sample B): banner, Ink blue, dividers, calm tags."
---

# Linear Project Dossier

Keep exactly one **Project Dossier** per Linear project, as a Linear Project Document named `Project Dossier - <Project Name>`. It is an engineering reference document for Ozil (MEP/BIM engineer), readable on an iPhone.

Use it when Ozil says things like "project dossier", "summarize project files", "classify these drawings", "add these files to the project", "update the project document", "review my finished work", or in Arabic "ملخص ملفات المشروع", "صنف الملفات دي", "زود الملفات دي للمشروع", "حدث ملف المشروع في لينيار", "اعمل كومنتس على الشغل اللي خلصته".

## Dossier vs. Linear issues

Linear issues own tasks, checkboxes, hours, priorities, due dates and statuses. The dossier never contains any of those: no `- [ ]`, no estimates, no task statuses. Its own `Issues` section is a submission-readiness engineering audit, unrelated to Linear task issues.

## Structure

1. **Banner, then header callout.** First line: a 1600 × 500 banner image made for this project with `banner("OZIL · <LOCATION IN CAPS>", "Project Dossier", "<Project Name>", out)` from `/mnt/project-files/ozil-brand/app-covers/mkcovers.py` (fonts from npm `@fontsource/fraunces` and `@fontsource/dm-sans`), uploaded with `prepare_file_upload`. Then the header callout (`> [!NOTE]`, Linear's default blue; Linear drops a custom callout colour) whose first line is `**Ozil · Project Dossier** · <date>`, then client and location, then active disciplines.
2. `>>> ## Incoming Files (N)`: one collapsible card per file (`+++ <file name> · <role>`), each with three plain bullets: What it is, What's inside, How to use it. Role tags: Primary (blue highlight), Reference, Detail, Old (plain text, no highlight).
3. `>>> ## Delivered Work (N)`: one bullet per delivered item, with its discipline tag.
4. `>>> ## Technical & Coordination Notes`: short notes, key numbers from the files.
5. `>>> ## Issues (N)`: a numbered index, then one card per issue `+++ N. <short clear title> — <High|Medium|Low|Resolved>` with "What's wrong" and numbered "How to solve it" steps in plain language. Order High (submission blockers) → Medium (coordination and QA gaps) → Low (drawing hygiene) → Resolved at the bottom. Severity tags in the index: High red highlight (the one red on the page), Medium blue highlight, Low and Resolved plain text.
6. `>>> ## Engineering Review`: dated `> [!NOTE]` callouts with `<!-- linear:callout icon=:mag: -->` before each, newest first.

Ozil look (Sample B, Dec 12): set the document colour to `#5B86D6` (Ink light) and icon `:clipboard:`; put a `---` divider line between every top-level `>>> ## ` section; no other highlight colours (no yellow, teal or orange).

Discipline tags: W.S (blue), Drainage (green), HVAC (purple), F.F (red). Always say "Water Supply", never "Plumbing".

## Workflow

1. **Find the files.** Project files live in his Google Drive, in the project's folder under `Duet` (01 Gina Office, 02 Alex Designs, 03 Freelance, 04 Engineering Tools). Read each file once.
2. **Read against the project's goal.**
   - DXF: inspect layers, blocks, xrefs, layouts and title blocks, pipe and duct sizes, elevation notes (BOD, COP, IL, BOT), overlaps, drainage invert continuity, typos.
   - PDF, Excel, images: read pages, title blocks, tables and schedules directly. For a large PDF, read only the pages you need.
   - DWG cannot be read here. Say so and ask for a DXF (ODA File Converter) or PDF export.
   - Never invent sizes, quantities or code clauses. Mark anything not checked as unchecked.
3. **Create or update, never duplicate.** Call `list_documents` on the project first. If the dossier exists, update it in place with `patch`; keep history. A superseded file gets the `Old` tag with a note of what replaced it.
4. **Save the summary so files aren't re-read.** Put each file's summary and key numbers in the dossier, so later work reads the dossier first and opens only the one page it needs.
5. **When Ozil finishes work:** add it to Delivered Work and bump (N), re-check Issues and move fixed ones to Resolved, add a dated Engineering Review callout, and post a short timestamped Linear comment on the project with `save_comment`.

## Guardrails

- No Markdown tables (they clip on iPhone): use numbered lists and collapsible cards.
- Leave out file clutter (file size, CAD version, save time).
- Simple everyday English in the document, even when chatting in Arabic.
- One dossier per project. Don't touch Linear issues, Notion or Drive from this skill unless Ozil asks.
- Show Linear items by plain names, never issue IDs.