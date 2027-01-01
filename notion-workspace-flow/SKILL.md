---
name: notion-workspace-flow
description: 'Route and save Ozil''s notes to Notion (Keep, Project Notes / Project Log, Design Notes) in his exact formats and the Ozil look (Sample B): covers, gray icons, calm colours.'
---

# Notion Workspace Flow

Route every Notion capture into the right pinned dashboard inside **Abdelrhman's Space** while applying Ozil's exact naming, hierarchy, formatting, and notification standards. Notion is the primary system and replaces legacy Google Docs (Project Notes), Google Keep, and Google Tasks.

## Global Rules

- **English-only content:** Write all Notion page titles, headings, tags, database properties, and body text in English only, even when the user chats in Arabic, unless the user explicitly asks for another language.
- **Discipline naming:** Treat `Water Supply` (`W.S`) and `Drainage` as separate disciplines rather than grouping them under generic `Plumbing`.
- **Strict system separation:** Keep Notion captures separate from Linear, Google Calendar, Google Drive, Google Keep, Google Tasks, and legacy Google Docs unless the user explicitly asks otherwise — **exception:** under the Project Log standing rule, if a logged fact changes a Linear task's date, scope, or detail, update that Linear task too and report it after.
- **Ozil look (Sample B, Dec 12):** every new page gets its section's cover (set `cover` on create/update) and a gray Notion icon, never an emoji: Project Notes cover `https://lh3.googleusercontent.com/d/1GVb3L78W_coCx6BZjcWw0GLuEWqc-T1b`, Design Notes cover `https://lh3.googleusercontent.com/d/1YHMqDwvKC-CSCJKfsMOzCDLhZP6YAnYh` (Notebooks and Topics too), Design Concept notes cover `https://lh3.googleusercontent.com/d/1piAZNfjVb2aVELmbrUoERlm_REAohy4C`, Keep cover `https://lh3.googleusercontent.com/d/1zDfIY4tdH7oqjf8qC1fXLxxdHe2mr6p_` (notes and Collections). Images live in Drive folder "Ozil Brand Assets" (`1VzQFN7pobK_LvoP5RPWr3bPjK96QHfE3`, link-viewable); put nothing else in that folder. Callouts use `gray_bg`; labels that carry information use blue text; at most one red label per page. Change only the look, never the structure.

## When to Use (Dashboard Routing)

Pick exactly one primary destination based on what the user wants to save:

| Intent | Target Dashboard | URL |
| :--- | :--- | :--- |
| Active MEP project log (`log <project>: ...`), coordination decision, or site note | **Project Notes** | `https://app.notion.com/p/0c51deb787c78203bd4a810881ef6cc5` |
| Reusable MEP engineering concept, code sizing method, or formula | **Design Notes** | `https://app.notion.com/p/Design-Notes-4301deb787c7816ebd51d605bf1d7153` |
| Date-based or exact-time reminder | **My Reminders** | `https://app.notion.com/p/My-Reminders-0051deb787c7837bb80e814f6a1f7901` |
| Daily chat answer, article, idea, AI/skill note, or `keep` command | **Keep** | `https://app.notion.com/p/Keep-e081deb787c78376bd7c8186346516d3` |

If the user sends `keep` with a date or time (e.g., `keep tomorrow 9pm`), save the note in **Keep** AND create the reminder in **My Reminders**.

## Trigger Words (Messy Input → Structured Note)

When a message starts with (or names) one of these words, route straight to that dashboard without asking which one, however random, mixed-language or unordered the content is:

| Trigger (any case, Arabic or English) | Dashboard |
| :--- | :--- |
| `log <project>: ...` (any language, however messy) | **Project Notes** (Project Log rule) |
| `keep`, `كيب` | **Keep** |
| `project notes`, `project note`, `pn`, `بروجكت نوتس` | **Project Notes** |
| `design notes`, `design note`, `dn`, `ديزاين نوتس` | **Design Notes** |

For every triggered capture:

1. **Read the shape first:** Fetch that dashboard's template (Design Concept for Design Notes) or, when it has no template, the newest existing note in that database, and copy its exact section order, headings, block types and label styles. Never invent new sections and never drop one.
2. **Rebuild the content into that shape:** Sort the user's scattered text, numbers, pasted chat, tables, images or files into the matching sections. Rewrite in crisp English; keep every number, unit, size and code reference exactly as given. Do not add design numbers, clauses or quantities the user did not give or that are not in his code files; leave a section short rather than guessing.
3. **Fill every property** the database has (Type, Notebook, Topics, Entry Type, Question Status, Standard, Clause, Authority, Format, Color, Date, Tags, Category, Collection, Pin, Starred) and link the full Topic → Notebook → Note chain, reusing existing Notebooks and Topics.
4. **Duplicate check before saving:** Search the target database. If a near-duplicate exists, ask with buttons Update / Save new / Skip.
5. **If something blocks a correct save** (e.g., Project Notes with no project named and none inferable), ask one question with choice buttons, never a typed answer.
6. **Confirm** in one short line in the chat language with the page link.

## Steps by Dashboard

### 1. Project Notes (Active MEP Projects)

Use for per-project engineering notes and running project logs tied to active Linear projects.

- **Databases:**
  - `Notes`: `collection://88d1deb7-87c7-83ea-ba31-07b7ba5cdb04`
  - `Notebooks` (Projects): `collection://7bd1deb7-87c7-8224-93d9-07dcc539f4d7`
  - `Topics` (Initiatives): `collection://2d81deb7-87c7-83ea-842c-87d68f11eb7d` (`Gina Consultant Office`, `Alex Designs`, `Freelance`, `Engineering Tools`)

#### Standing Rule: Project Log (`log <project>: ...`)

Apply every time, in every chat, whenever Ozil writes `log <project>: ...` in any language, however messy:

- **Where:** `Project Notes` > Databases > `Notes` (`collection://88d1deb7-87c7-83ea-ba31-07b7ba5cdb04`). Running project facts go here, **not** in the Linear dossier.
- **One note per message:** Make ONE note per log message, even if it holds several facts.
- **Title:** `<Project> — <short topic>` (e.g., `Warehouses — HAP Inputs & Site Location`). No date and no word `Log` in the title.
- **Date:** Put it only in the `Date` property.
- **Body:** One dated line per fact, cleaned up in clear English. Put any images at the end.
- **Properties:**
  - `Entry Type` (select): `Decision`, `Client request`, `Design change`, `Info received`, or `Open question`
  - `Question Status` (select): `Open` or `Closed` (set only for open questions)
  - `Type`: the discipline (`W.S`, `Drainage`, `HVAC`, `F.F`)
  - `Notebook`: link the project (and `Topics` for the initiative)
- **No invention:** Never invent numbers, code clauses, or quantities. Mark anything unclear `to confirm`.
- **Linear task sync:** If a logged fact changes a task in Linear (a date, scope, or detail), update that task too and tell Ozil after.
- **Schema preservation:** Keep existing database fields and templates as they are. If `Entry Type` or `Question Status` is missing, add them as select fields.

#### Open Design Questions & RFI Notes (Meeting / Coordination Questions)

Use this exact format whenever saving open project questions, RFIs, or assumptions to confirm in **Project Notes**:

1. **No dates in the body:** Never put `YYYY-MM-DD` dates on checklist lines (the date belongs only in the `Date` property).
2. **Plain, everyday English:** Write each question in simple, direct, easy-to-read English that Ozil can ask naturally in a meeting—avoid dense jargon or stiff formal RFI wording while keeping exact numbers, room tags, and units accurate.
3. **Group by who you're asking:** Organize checklists under blue `###` section headings by recipient/discipline (e.g., `Client / Operations`, `Architect`, `Structural Engineer`, `Electrical Engineer`), with a bold short topic lead-in on each checkbox:

```markdown
### <span color="blue">Client / Operations</span>

- [ ] **Short topic:** Plain, direct question with exact numbers or assumptions to confirm?

### <span color="blue">Architect</span>

- [ ] **Short topic:** Plain, direct question with exact dimensions or room tags?
```

4. **Properties & Look:** Set `Entry Type: Open question`, `Question Status: Open`, `Type` to the discipline (`W.S`, `Drainage`, `HVAC`, `F.F`), link `Notebook` and `Topics`, put the date in `Date` only, use a gray Notion icon (`icons/thinking_lightgray` or `icons/thought_gray`, no emoji), and apply the Project Notes cover.

#### General Project Notes Formatting

1. Set `Type` to the colored MEP discipline (`W.S` Blue, `Drainage` Green, `HVAC` Purple, `F.F` Red).
2. Link both `Notebook` (the matching project) and `Topics` (the matching initiative).
3. Write notes in crisp, plain, easy-to-scan English—keep exact sizes, units, zones, and code names, and keep dates in the `Date` property rather than repeating `YYYY-MM-DD` on every checklist line (unless logging a multi-date Project Log timeline).
4. Set the note's icon to `icons/thought_gray` (quick fleeting note) or `icons/book_gray` (code or reference note), and its cover to the Project Notes cover.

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
- **Image upload route:** Direct Notion file upload (`api.notion.com`) may be blocked by the network. Use Google Drive `create_file` into `Design Notes Code Screenshots` (from a file under `/home/user`, not `/tmp`), then `notion-create-attachment` with `https://lh3.googleusercontent.com/d/<FILE_ID>` and embed the returned `file-upload://` source.
