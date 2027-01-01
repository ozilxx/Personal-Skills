---
name: new-project-kickoff
description: 'Kick off a new MEP or engineering project across Linear, Notion, and Google Drive in a single step. Use whenever Ozil says "new project", "kick off project", "start a new project", "open a new project", or in Arabic "مشروع جديد: [name]" for Gina Office, Alex Designs, Freelance, Side Work, Engineering Tools, or Site Work. Creates the Linear project with milestones and Project Dossier, the Notion Project Notes notebook, and the Google Drive project folders under Ozil Work / 01 Projects after checking for duplicates.'
---

# New Project Kickoff

Stand up a new project in one coordinated pass across Linear, Notion, and Google Drive so every tool starts in sync with zero duplicates and Ozil's exact structure.

## When to Use

- Ozil sends a quick kickoff line such as `مشروع جديد: [Project Name] - Gina` or `New project: [Project Name] - Side Work`.
- Ozil asks to set up, initialize, or open a new MEP project across Linear, Notion, and Drive.

## Steps

### 1. Parse Inputs & Clarify Missing Essentials

Extract these fields from Ozil's message (ask with a quick multiple-choice prompt only if stream or project type is genuinely unclear):

- **Project Name**: Clean English title (translate or normalize Arabic names into crisp English).
- **Work Stream & Initiative**:
  - `Gina Office` (Linear label `Gina Office`, Initiative `Gina Consultant Office`, Drive parent `Ozil Work / 01 Projects / Gina`).
  - `Side Work` (Linear label `Side Work`, Initiative `Freelance` or `Alex Designs` or `Engineering Tools`, Drive parent matching `Freelance`, `Alex Designs`, `Engineering Tools`, or `Site Work`).
- **Project Type (for Linear Milestones)**:
  - `Design`: `Concept / Basis of Design`, `Calculations & Equipment Sizing`, `Design Drawings & Details`, `BOQ & Specs`, `Final Submission`.
  - `Shop Drawings`: `Shop Drawings`, `Quantity Takeoffs`, `BOQ & Consultant Alignment`, `Calculations & Technical Verification`.
  - `Side Work` (flat): no milestones unless Ozil asks for them.
- **Initial State**: Default to `In Progress` unless Ozil says `Planned` or `Backlog`.

### 2. Pre-Save Duplicate Check

Before creating anything, check for an existing project with the same or similar name across all 3 platforms (following `duplicate-checker`):

- Search Linear projects in Team `Ozil`.
- Search Notion `Project Notes > Notebooks` (`collection://7bd1deb7-87c7-8224-93d9-07dcc539f4d7`).
- Check the target parent folder under Google Drive `Ozil Work / 01 Projects` (`1VDbvB6_SXhuvS68B7jRypJUouvOI6DtI`).

If a match already exists in any of the 3 places, skip recreating that piece, link to the existing one, and report it clearly.

### 3. Create in Linear

1. Create the project in Team `Ozil` (`OZI`) with the matching stream label (`Gina Office` or `Side Work`), linked to its Initiative, and assigned to Ozil.
2. Add the matching Milestones for `Design` or `Shop Drawings` projects (leave flat for `Side Work`).
3. Create the `Project Dossier - <Project Name>` document attached to the project using `linear-project-dossier` (Ozil Sample B look, engineering reference only - no checkboxes, hours, or task statuses).

### 4. Create in Notion

1. Follow `notion-workspace-flow` to create a new `Notebook` page inside `Project Notes > Notebooks` (`collection://7bd1deb7-87c7-8224-93d9-07dcc539f4d7`).
2. Name it `<Project Name>` in English and link its `Topic` relation to the matching Initiative (`Gina Consultant Office`, `Alex Designs`, `Freelance`, or `Engineering Tools`).
3. Keep existing Notion database templates and block structure intact.

### 5. Create Folders in Google Drive

1. Inside `Ozil Work / 01 Projects` (`1VDbvB6_SXhuvS68B7jRypJUouvOI6DtI`), locate the matching category folder (`Gina`, `Alex Designs`, `Freelance`, `Engineering Tools`, or `Site Work`).
2. Create `<Project Name>` inside that category folder.
3. Inside `<Project Name>`, create the 5 standard subfolders:

- `01 Inputs`
- `02 Calcs`
- `03 Models`
- `04 Issued`
- `05 Correspondence`

### 6. Confirm in Chat

Deliver a concise confirmation (matching Ozil's chat language, English for all created names, never exposing raw Linear issue IDs or internal IDs) with direct clickable links to:

- Linear Project + Project Dossier
- Notion Project Notes Notebook
- Google Drive project folder

End with tappable action cards for the natural next step (for example, adding initial tasks in Linear, logging kickoff notes in Notion, or adding a submission deadline to Google Calendar).

## Gotchas

- Never put project folders inside `Ozil Studio` (reserved for assistant-created deliverables and brand assets) or `Work Flow` (legacy). Always use `Ozil Work / 01 Projects`.
- Never create Google Calendar events during project kickoff unless Ozil explicitly gives a submission deadline.
- Never invent project scope, disciplines, dates, or client details in the Linear Dossier or Notion Notebook. Leave unconfirmed fields clean or marked `to confirm`.
- Always write all created Linear, Notion, and Drive names in English even when Ozil sends the kickoff command in Arabic.
