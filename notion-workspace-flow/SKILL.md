---
name: "notion-workspace-flow"
description: "Route and save Ozil's notes to Notion (Keep, Project Notes, Design Notes) in his exact formats and the Ozil look (Sample B): covers, gray icons, calm colours."
---

# Notion Workspace Flow

Route every Notion capture into the right pinned dashboard inside **Abdelrhman's Space** while applying Ozil's exact naming, hierarchy, formatting, and notification standards. Notion is the primary system and replaces legacy Google Docs (Project Notes), Google Keep, and Google Tasks.

## Global Rules

- **English-only content:** Write all Notion page titles, headings, tags, database properties, and body text in English only, even when the user chats in Arabic, unless the user explicitly asks for another language.
- **Discipline naming:** Treat `Water Supply` (`W.S`) and `Drainage` as separate disciplines rather than grouping them under generic `Plumbing`.
- **Strict system separation:** Keep Notion captures separate from Linear, Google Calendar, Google Drive, Google Keep, Google Tasks, and legacy Google Docs unless the user explicitly asks otherwise.
- **Ozil look (Sample B, Dec 12):** every new page gets its section's cover (set `cover` on create/update) and a gray Notion icon, never an emoji: Project Notes cover `https://lh3.googleusercontent.com/d/1GVb3L78W_coCx6BZjcWw0GLuEWqc-T1b`, Design Notes cover `https://lh3.googleusercontent.com/d/1YHMqDwvKC-CSCJKfsMOzCDLhZP6YAnYh` (Notebooks and Topics too), Design Concept notes cover `https://lh3.googleusercontent.com/d/1piAZNfjVb2aVELmbrUoERlm_REAohy4C`, Keep cover `https://lh3.googleusercontent.com/d/1zDfIY4tdH7oqjf8qC1fXLxxdHe2mr6p_` (notes and Collections). Images live in Drive folder "Ozil Brand Assets" (`1VzQFN7pobK_LvoP5RPWr3bPjK96QHfE3`, link-viewable); put nothing else in that folder. Callouts use `gray_bg`; labels that carry information use blue text; at most one red label per page. Change only the look, never the structure.

## When to Use (Dashboard Routing)

Pick exactly one primary destination based on what the user wants to save:

| Intent | Target Dashboard | URL |
| :--- | :--- | :--- |
| Active MEP project log, coordination decision, or site note | **Project Notes** | `https://app.notion.com/p/0c51deb787c78203bd4a810881ef6cc5` |
| Reusable MEP engineering concept, code sizing method, or formula | **Design Notes** | `https://app.notion.com/p/Design-Notes-4301deb787c7816ebd51d605bf1d7153` |
| Date-based or exact-time reminder | **My Reminders** | `https://app.notion.com/p/My-Reminders-0051deb787c7837bb80e814f6a1f7901` |
| Daily chat answer, article, idea, AI/skill note, or `keep` command | **Keep** | `https://app.notion.com/p/Keep-e081deb787c78376bd7c8186346516d3` |

If the user sends `keep` with a date or time (e.g., `keep tomorrow 9pm`), save the note in **Keep** AND create the reminder in **My Reminders**.

## Steps by Dashboard

### 1. Project Notes (Active MEP Projects)

Use for per-project engineering notes tied to active Linear projects.

- **Databases:**
  - `Notes`: `collection://88d1deb7-87c7-83ea-ba31-07b7ba5cdb04`
  - `Notebooks` (Projects): `collection://7bd1deb7-87c7-8224-93d9-07dcc539f4d7`
  - `Topics` (Initiatives): `collection://2d81deb7-87c7-83ea-842c-87d68f11eb7d` (`Gina Consultant Office`, `Alex Designs`, `Freelance`, `Engineering Tools`)

1. Set `Type` to the colored MEP discipline (`W.S` Blue, `Drainage` Green, `HVAC` Purple, `F.F` Red).
2. Link both `Notebook` (the matching project) and `Topics` (the matching initiative).
3. Write notes in crisp, direct technical MEP English: one scannable sentence per item with exact pipe sizes, units, zones, and code names.
4. Set the note's icon to `icons/thought_gray` (quick fleeting note) or `icons/book_gray` (code or reference note), and its cover to the Project Notes cover.
5. Format checklist items in the exact calm blue/gray style:

```markdown
- [ ] <span color="gray">YYYY-MM-DD</span> · <b><span color="blue">Discipline / Area</span></b> - Tight technical note with exact sizes, units, and code reference.
```

### 2. Design Notes (Reusable MEP Engineering Concepts)

Use for project-independent Zettelkasten engineering references and code sizing guides.

- **Databases and Templates:**
  - `Notes`: `collection://7881deb7-87c7-824b-b66e-0776c0fa136b` (`Design Concept` template ID: `4301deb787c7813ba066c7709c81cd66`)
  - `Notebooks`: `collection://2061deb7-87c7-82f8-83c4-8706fe15d31d` (default template ID: `a431deb787c783cdb09b0143a2717111`)
  - `Topics`: `collection://e6e1deb7-87c7-838d-809c-876c541594fc` (default template ID: `d781deb787c783459b55011ac578e6f8`)

1. **Apply Concept-Only naming:** Give the note a short, clean concept title with zero discipline, system, or code prefixes (e.g., `Vertical Stack & Box Gutter Sizing`, not `Storm Drainage - Vertical Stack & Box Gutter Sizing`). Discipline (`Type`), system (`Notebook`), domain (`Topics`), and code (`Standard`, `Clause`) belong in database properties so titles stay uncluttered.
2. **Link the full Topic -> Notebook -> Note chain:** Never leave `Notebooks` or `Topics` empty. Reuse existing entries or create new ones using each database's default template so all gallery views and counters populate automatically. Fill all relevant properties (`Type`, `Standard`, `Clause`, `Authority`, `Format`, `Color: MEP / Work`, `Date`).
3. **Follow the `Design Concept` template flow** in plain, summarized English:
   - Concept Summary and Code/Clause callout: `gray_bg` with icon `/icons/ruler_gray.svg`, labels as `<b><span color="blue">Concept Summary:</span></b>` and `<b><span color="blue">Code / Clause:</span></b>`; page icon `icons/ruler_gray`; Design Concept cover
   - Clear Step-by-Step Flow to reach the design goal
   - Governing Equations and Plain-Language Parameter Table
   - Code Excerpts and Tables (Images) inside toggles; the note callout there uses icon `/icons/photo-landscape_gray.svg`
   - Design Rules and Limits (Limit / Exception / Practical Rule of Thumb); only `Limit / Criterion:` is red (`<b><span color="red">Limit / Criterion:</span></b>`)
   - A `---` divider line between the main sections (before Governing Equations, the Code Excerpts toggle, Design Rules and the Worked Example toggle)
   - Worked Example / Quick Check toggle
4. **Enforce mobile-first formatting:**
   - Put only one short formula per display equation block (`$$`). Never combine two equations or parenthetical shortcuts on a single `$$` line, because long equations clip on mobile screens.
   - Keep parameter tables to 3 compact columns: `Symbol`, `Parameter (Units)`, `Quick Note`.
5. **Embed real code screenshots from Google Drive:**
   - Crop code tables and excerpts directly from the user's own Google Drive PDFs (e.g., `SBC701.pdf`, `IPC.pdf`), never from external websites.
   - Upload cropped PNGs to the shared Google Drive folder `Design Notes Code Screenshots` (folder ID: `1zvstlc08s6T8YmNx07OC0uGSFQaav2Cw` inside `MEP Data Library`).
   - Import each PNG natively into Notion via `notion-create-attachment` using `https://lh3.googleusercontent.com/d/<FILE_ID>` and embed the returned `<image source="file-upload://...">` inside the note instead of retyping code tables in Markdown.

### 3. My Reminders (Tasks and Timed Alerts)

Use whenever the user asks to be reminded of something on a date or at an exact time.

- **Target:** `https://app.notion.com/p/My-Reminders-0051deb787c7837bb80e814f6a1f7901` (`tasks` database, default alert `On day of event (9:00 AM)` enabled on `Date`).

1. **Always set the `Due` property** (`today`, `this week`, `next week`, etc.). Leaving `Due` empty traps the reminder in the top `enter task` quick-capture box instead of moving it into the `things to tackle` board.
2. **Date-only reminders:** Setting `Date` via API is sufficient; the default 9:00 AM alert fires automatically.
3. **Exact-time reminders:** Because Notion's API cannot toggle per-item `Remind: At time of event`, open the created reminder in Notion via browser automation, enable `Include time` with the exact requested time (local timezone `UTC+2`), and set `Remind -> At time of event` on the `Date` picker so Notion sends a native mobile push notification at that exact minute.

### 4. Keep (Daily Captures and `keep` Command)

Use for general chat answers, articles, ideas, and AI or skill references.

- **Target:** `Notes Hub` (`https://app.notion.com/p/8e41deb787c7820e9926017aa4cbb493`) inside pinned **Keep**. Fetch the database first to confirm its `collection://` `data_source_id`.

1. Write a concise English `Name`, structured Notion Markdown body, and preserve all verified source URLs.
2. Auto-assign 1 to 2 English `Tags`, matching `Category`, and matching `Collection` relation:
   - `AI / Skills / Tools` (Blue, `https://app.notion.com/p/AI-Skills-Tools-42f1deb787c780ec898df0d8ce11a3ae`) for `AI`, `Skills`, `Tools`, `AGY`
   - `MEP / Work` (Green, `https://app.notion.com/p/MEP-Work-42f1deb787c780ddb650c25504025107`) for `MEP`, `Work`
   - `Learning / General` (Yellow, `https://app.notion.com/p/Learning-General-42f1deb787c780ccaa88df27dc7cae72`) for `Learning`, `General`
   - `Personal` (Purple, `https://app.notion.com/p/Personal-42f1deb787c780b8abddc0f361d8f7f0`) for `Personal`
3. Set `Pin: "__NO__"`, `Starred: "__NO__"`, the Keep cover, and a gray Notion icon by Collection (no emoji): `icons/wrench_gray` for MEP / Work, `icons/flash_gray` for AI / Skills / Tools, `icons/book_gray` for Learning / General, `icons/clipping_gray` for Personal.

## Confirmation

After saving, confirm briefly in the user's conversation language with clickable links to every created or updated Notion page (and the confirmed alert time if a reminder was created).

## Gotchas

- **Do not prefix Design Notes titles:** Adding `HVAC -` or `IPC 2021 -` duplicates database properties and breaks the Concept-Only standard.
- **Do not skip `Due` in My Reminders:** An empty `Due` bucket hides the reminder from the active `things to tackle` board.
- **Do not stop at API `Date` for exact-time reminders:** Without setting `Include time` and `Remind -> At time of event` in the Notion UI, mobile push notifications will not fire at the requested minute.
- **Do not scrape code tables from websites:** Always pull code excerpts and screenshots from the user's Google Drive code PDFs.
- **If a reminder time is vague** (e.g., "later"), save the Keep note first and ask for the exact date and time before creating the reminder.