# Antigravity Skills

A collection of 25 skills used in Claude and Google Antigravity (AGY), covering MEP engineering design automations, document workflows, research, browser and computer control, AI prompt optimization, and writing refinement.

---

## Included Skills

| Skill | Description |
| :--- | :--- |
| **`47`** | Turn rough prompts or ideas into finished, ready-to-send prompts optimized for Opus 4.7 in Claude's chat apps. |
| **`artifact-emulator`** | Preview artifacts in the real artifact viewer, capture screenshots, and inspect console errors with Playwright. |
| **`bodr-file-generating`** | Generate a formal MEP Basis of Design Report covering Fire Protection, HVAC, and Plumbing & Drainage for KSA / GCC / MENA projects. |
| **`built-in-browser`** | Use Claude's built-in browser pane, including tabs, page reading, site approvals, and linked-computer sessions. |
| **`cad-design-ai-skills`** | Mechanical MEP reference library for design checks, BOQs, quantity takeoff, rate analysis, and CAD/DXF/DWG automation. |
| **`chrome-browser`** | Use Claude in Chrome with the user's real tabs and sign-ins, including forms, screenshots, logs, and recordings. |
| **`computer-use`** | View and control desktop applications through Claude's computer-use tools, with safety rules for sensitive actions. |
| **`deep-research`** | Research topics across multiple sources and synthesize comprehensive narrative reports, optionally coordinating subagents. |
| **`doc-coauthoring`** | Co-author documentation, proposals, technical specs, and decision documents through a structured review workflow. |
| **`docs`** | Create and manage editable, shareable documents that can export to Word, PDF, Markdown, or Google Docs. |
| **`google-workspace`** | Create and modify Google Drive, Docs, Sheets, and Slides files, with helpers for document and slide layout. |
| **`humanizer`** | Remove signs of AI-generated writing to make text sound natural and human-written, with optional voice matching. |
| **`import-memory`** | Import a memory export from another AI assistant into Claude's memory additively and conversationally. |
| **`learn`** | Teach concepts, explain mechanisms, build learning paths, and create quizzes or flashcards for understanding. |
| **`mep-boiler-load`** | Size domestic hot-water heaters and storage from fixture counts using the ASHRAE / ASPE method, with Excel output. |
| **`mep-coordination`** | Coordinate architecture with MEP plant rooms, shafts, risers, service zones, routes, access, penetrations, and clashes. |
| **`mep-pipe-takeoff`** | Produce diameter-and-length pipe takeoffs from single-line DXF/DWG water-supply drawings into Excel. |
| **`mep-project-orchestrator`** | Turn an MEP consulting scope into a scheduled ClickUp project and a deliverable-driven completion strategy. |
| **`mep-pump-calcs`** | Calculate lifting/transfer and booster pump flow, head, velocity, shaft power, and motor size in Excel sheets. |
| **`morning`** | Render the user's morning brief as a styled HTML artifact or schedule it as a recurring weekday task. |
| **`ozil-work-sorter`** | Sort Ozil's Google Drive work files, maintain indexes and logs, and add reading material to Gemini notebooks. |
| **`pdf`** | Read, create, edit, combine, split, secure, OCR, and extract content from PDF files. |
| **`project-daily-linear-check`** | Schedule a daily check that writes Claude project work into Linear before the Daily schedule sync. |
| **`verification-loop`** | Verify non-trivial deliverables through repeatable checks, fixes, re-checks, and independent validation. |
| **`water-routing`** | Route cold/hot water supply piping into DXF/DWG floor plans with approval gates, QA checks, and versioned output. |

---

## Installation & Sync on Any PC

### 1. One-Command Setup
To clone and install all skills directly into your global Antigravity configuration directory, run the following in PowerShell:

```powershell
git clone https://github.com/ozilxx/Personal-Skills.git "$HOME\.gemini\config\skills"
```

### 2. Update Existing Skills
To pull the latest updates to your skills:

```powershell
git -C "$HOME\.gemini\config\skills" pull
```

---

## Raw `.skill` Archives
Original `.skill` archive packages are backed up as binary assets under the GitHub Releases section of this repository.
