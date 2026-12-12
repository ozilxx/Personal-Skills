# Ozil's Personal Skills

The one shared set of AI skills that every AI Ozil uses reads from: Claude, Claude Code, Antigravity, Codex, OpenCode and others. It covers MEP engineering design automation, workflow tools (Linear, Notion, Google Drive), the OZIL brand, writing, and backup copies of Claude's built-in skills.

## How this repo is organised

- **One folder per skill, at the top level.** Each folder holds a `SKILL.md` (with `name` and `description` frontmatter) plus any `references/`, `scripts/` or `assets/` it needs. Folders stay flat on purpose: every AI finds skills as top-level folders, so grouping happens in the index below, not in the folder tree.
- **`skills.json` is the index.** It lists every skill with its area, owner (`mine` or `anthropic`), last update date and a one-line summary.
- **`scripts/build_index.py`** checks every skill against the index and rebuilds the tables in this README. Run it after adding, removing or editing a skill:
  ```bash
  python scripts/build_index.py
  ```
- **`AGENTS.md`** tells any AI working in this repo how to add or change a skill.
- **Changes arrive as pull requests.** The `main` branch is what every AI reads, so updates are made on a branch and merged once reviewed.

## Setup on a Windows PC

Clone once, then link each AI's skills folder to that one copy, so a single `git pull` updates every AI.

### 1. Antigravity (the main copy)

```powershell
git clone https://github.com/ozilxx/Personal-Skills.git "$HOME\.gemini\config\skills"
```

### 2. Link the other AIs to it

Run only the lines for the AIs you use. If a folder already exists there, rename it first and move any skill that is not in this repo into the repo.

```powershell
# Claude Code (OpenCode also reads this folder)
New-Item -ItemType Junction -Path "$HOME\.claude\skills" -Target "$HOME\.gemini\config\skills"

# Codex
New-Item -ItemType Junction -Path "$HOME\.codex\skills" -Target "$HOME\.gemini\config\skills"

# OpenCode's own folder (optional, if you don't use the Claude Code link)
New-Item -ItemType Junction -Path "$HOME\.config\opencode\skills" -Target "$HOME\.gemini\config\skills"
```

For any other tool, point its skills setting at `$HOME\.gemini\config\skills`.

### 3. Claude (app and web)

Claude keeps its skills in your Claude account. This repo holds a copy of each one, and a regular check brings changes made in Claude into this repo as a pull request.

### Update

```powershell
git -C "$HOME\.gemini\config\skills" pull
```

## Skills

<!-- SKILLS:START -->
34 skills. Each one is a top-level folder with a `SKILL.md`.

### MEP engineering (8)

| Skill | What it does | Updated |
| :--- | :--- | :--- |
| [`bodr-file-generating`](bodr-file-generating/SKILL.md) | Generate a formal MEP Basis of Design Report covering Fire Protection, HVAC, and Plumbing & Drainage for KSA / GCC / MENA projects. | 2026-06-12 |
| [`cad-design-ai-skills`](cad-design-ai-skills/SKILL.md) | Mechanical MEP reference library for design checks, BOQs, quantity takeoff, rate analysis, and CAD/DXF/DWG automation. | 2026-11-23 |
| [`mep-boiler-load`](mep-boiler-load/SKILL.md) | Size domestic hot-water heaters and storage from fixture counts using the ASHRAE / ASPE method, with Excel output. | 2026-11-08 |
| [`mep-coordination`](mep-coordination/SKILL.md) | Coordinate architecture with MEP plant rooms, shafts, risers, service zones, routes, access, penetrations, and clashes. | 2026-11-23 |
| [`mep-pipe-takeoff`](mep-pipe-takeoff/SKILL.md) | Produce diameter-and-length pipe takeoffs from single-line DXF/DWG water-supply drawings into Excel. | 2026-11-08 |
| [`mep-project-orchestrator`](mep-project-orchestrator/SKILL.md) | Turn an MEP consulting scope into a scheduled ClickUp project and a deliverable-driven completion strategy. **Follow-up:** Still builds projects in ClickUp; Ozil plans in Linear now. | 2026-05-29 |
| [`mep-pump-calcs`](mep-pump-calcs/SKILL.md) | Calculate lifting/transfer and booster pump flow, head, velocity, shaft power, and motor size in Excel sheets. | 2026-11-08 |
| [`water-routing`](water-routing/SKILL.md) | Route cold/hot water supply piping into DXF/DWG floor plans with approval gates, QA checks, and versioned output. | 2026-11-08 |

### Workflow and tools (5)

| Skill | What it does | Updated |
| :--- | :--- | :--- |
| [`linear-project-dossier`](linear-project-dossier/SKILL.md) | Build or update a Project Dossier document in Linear for one of Ozil's projects, in the Ozil look. | 2026-12-12 |
| [`notion-workspace-flow`](notion-workspace-flow/SKILL.md) | Route and save notes to Notion (Keep, Project Notes, Design Notes) in Ozil's formats and look. | 2026-12-12 |
| [`ozil-work-sorter`](ozil-work-sorter/SKILL.md) | Sort Ozil's Google Drive work files, maintain indexes and logs, and add reading material to Gemini notebooks. | 2026-11-13 |
| [`project-daily-linear-check`](project-daily-linear-check/SKILL.md) | Schedule a daily check that writes Claude project work into Linear before the Daily schedule sync. **Follow-up:** 4:45 PM daily check may duplicate the 5:45 PM evening sync in Claude. | 2026-11-17 |
| [`verification-loop`](verification-loop/SKILL.md) | Verify non-trivial deliverables through repeatable checks, fixes, re-checks, and independent validation. | 2026-11-17 |

### Brand and design (2)

| Skill | What it does | Updated |
| :--- | :--- | :--- |
| [`liquid-glass`](liquid-glass/SKILL.md) | Add Apple-style liquid glass UI to a React app, or build a standalone glass page, with the bundled Liquid Glass UI kit. | 2026-12-09 |
| [`ozil-brand`](ozil-brand/SKILL.md) | Apply the OZIL brand (colours, fonts, Liquid Glass, backgrounds, logo, voice) to anything visual made for Ozil. | 2026-12-12 |

### Writing and prompts (2)

| Skill | What it does | Updated |
| :--- | :--- | :--- |
| [`47`](47/SKILL.md) | Turn rough prompts or ideas into finished, ready-to-send prompts optimized for Opus 4.7 in Claude's chat apps. **Follow-up:** Written for Opus 4.7; newer Claude models are out. | 2026-05-15 |
| [`humanizer`](humanizer/SKILL.md) | Remove signs of AI-generated writing to make text sound natural and human-written, with optional voice matching. | 2026-04-25 |

### Anthropic built-in (backup copies) (17)

| Skill | What it does | Updated |
| :--- | :--- | :--- |
| [`artifact-emulator`](artifact-emulator/SKILL.md) | Preview artifacts in the real artifact viewer, capture screenshots, and inspect console errors with Playwright. | 2026-12-11 |
| [`built-in-browser`](built-in-browser/SKILL.md) | Use Claude's built-in browser pane, including tabs, page reading, site approvals, and linked-computer sessions. | 2026-12-10 |
| [`chrome-browser`](chrome-browser/SKILL.md) | Use Claude in Chrome with the user's real tabs and sign-ins, including forms, screenshots, logs, and recordings. | 2026-12-10 |
| [`computer-use`](computer-use/SKILL.md) | View and control desktop applications through Claude's computer-use tools, with safety rules for sensitive actions. | 2026-12-02 |
| [`deep-research`](deep-research/SKILL.md) | Research topics across multiple sources and synthesize comprehensive narrative reports, optionally coordinating subagents. | 2026-09-14 |
| [`doc-coauthoring`](doc-coauthoring/SKILL.md) | Co-author documentation, proposals, technical specs, and decision documents through a structured review workflow. | 2026-09-14 |
| [`docs`](docs/SKILL.md) | Create and manage editable, shareable documents that can export to Word, PDF, Markdown, or Google Docs. | 2026-09-30 |
| [`docx`](docx/SKILL.md) | Create, read, and edit Word documents and templates, including tracked changes, tables, and formatting. | 2026-12-05 |
| [`google-workspace`](google-workspace/SKILL.md) | Create and modify Google Drive, Docs, Sheets, and Slides files, with helpers for document and slide layout. | 2026-11-30 |
| [`import-memory`](import-memory/SKILL.md) | Import a memory export from another AI assistant into Claude's memory additively and conversationally. | 2026-11-24 |
| [`learn`](learn/SKILL.md) | Teach concepts, explain mechanisms, build learning paths, and create quizzes or flashcards for understanding. | 2026-09-14 |
| [`morning`](morning/SKILL.md) | Render the user's morning brief as a styled HTML artifact or schedule it as a recurring weekday task. | 2026-09-14 |
| [`pdf`](pdf/SKILL.md) | Read, create, edit, combine, split, secure, OCR, and extract content from PDF files. | 2026-12-01 |
| [`pptx`](pptx/SKILL.md) | Create, read, and edit PowerPoint decks and templates. | 2026-12-05 |
| [`skill-creator`](skill-creator/SKILL.md) | Create and improve skills, then test them with evals and benchmarks. | 2026-12-07 |
| [`theme-factory`](theme-factory/SKILL.md) | Style slides, docs, and HTML pages with one of 10 preset themes or a newly generated one. | 2026-09-14 |
| [`xlsx`](xlsx/SKILL.md) | Open, edit, build, and fix spreadsheets (.xlsx, .csv, .tsv) with formulas, formatting, and charts. | 2026-12-05 |
<!-- SKILLS:END -->

## Raw `.skill` archives

Original `.skill` archive packages are backed up as assets under this repository's GitHub Releases.
