---
name: duplicate-checker
description: Check for duplicated files, notes, reminders, sources, or records across all of Ozil's workflows (Notion Keep, Design Notes, Project Notes, My Reminders, Google Drive / Ozil Work / Library, Gemini Notebooks, and Linear) both proactively before saving/creating/uploading anything and on demand when asked to audit for duplicates. Trigger whenever saving, uploading, creating, or organizing files, notes, or sources in any workflow, or when the user asks to check, find, audit, or clean up duplicates.
---

# Duplicate Checker

Prevent and detect duplicated files, notes, reminders, and sources across every workflow before saving new items or during on-demand cleanup audits. Never delete, overwrite, or merge duplicates automatically; always report matches clearly and let the user decide.

## Covered Workflows

- **Notion (`Abdelrhman's Space`):** Pinned **Keep** (`Notes Hub`), **Design Notes**, **Project Notes**, and **My Reminders** (`tasks`).
- **Google Drive:** `Ozil Work` (project folders, `00 Inbox`, `Library`, `03 Codes`), `MEP Data Library`, and root/shared folders.
- **Gemini Notebooks (NotebookLM):** `Ozil Library` discipline notebooks (General MEP, HVAC, Firefighting, Water Supply, Drainage) and any project notebooks.
- **Linear & Workspace Docs:** Project documents, dossiers, issues, and Google Docs/Sheets/Slides when creating or logging new items.

## When to Use

- **Pre-Save Guard (Automatic):** Before creating a new Notion note or reminder, uploading or moving a file in Google Drive, adding a source to a Gemini Notebook, or creating a new Linear document/issue.
- **On-Demand Audit:** Whenever the user asks to check for duplicates, duplicated content, repeated files, or redundant notes in any specific workspace or across all workflows.

## Steps

### Mode A: Pre-Save Guard (Before Creating, Saving, or Uploading)

1. Identify the target destination (Notion database/dashboard, Google Drive folder, Gemini Notebook, or Linear project) and extract key identifiers for the new item: title or filename, core topic/command, source URL, and revision/date.

2. Query the target destination first:
   - **Notion:** Query the target data source via `notion-query-data-sources` (or `notion-search`) to list existing titles/entries.
   - **Google Drive:** Search the target folder and parent library via `drive:search_files` using normalized keywords (ignore copy suffixes like `(1)`, `v2`, `final`, or date prefixes).
   - **Gemini Notebooks:** List existing sources via `notebooklm:list_sources` before calling `notebooklm:batch_create_sources`.
   - **Linear / Other Tools:** Search existing docs/issues in the target project before creating a new record.

3. Verify candidate matches by reading their actual content or metadata (never rely on titles or snippets alone):
   - Fetch full Notion page content via `notion-fetch`, or check Drive file metadata/size/path via `drive:get_file_metadata`.
   - Distinguish between **exact duplicates** (same content/file/fix), **newer revisions** (updated version of an existing file), and **partial overlaps** (different angle or extra details on the same topic).

4. If any duplicate or strong overlap is found, **pause before saving**:
   - Show each matching item with a clickable link, date/location, and a brief 1-2 line comparison of what is already saved vs. what is new.
   - Ask the user to choose:
     - **Skip** (keep existing item as-is)
     - **Merge / Update** (add new details or replace the existing item)
     - **Save as new** (keep both)
     - **Replace / Trash older** (only when the user explicitly confirms deletion)

5. If no duplicate is found, proceed directly with saving without slowing down the user.

### Mode B: On-Demand Duplicate Audit

1. Scope the audit to the system(s) the user named (or all connected workflows if they asked for a full check).

2. List all items in scope and group candidates by normalized title, filename, URL, command, or topic.

3. Read the full content or file metadata of every candidate pair/group to confirm real duplication vs. distinct items with similar names.

4. Present a concise audit report grouped into:
   - **Confirmed Duplicates:** Exact or near-exact matches with clickable links, dates, tags/folders, and key differences.
   - **Overlapping / Related Items (Optional):** Items covering related ground that may be worth merging.
   - **Extra Cleanup Spotted (Optional):** Blank/untitled pages or leftover template items noticed during the scan.

5. Wait for the user's explicit instruction before deleting, archiving, or merging any item.

## Gotchas

- Never delete, trash, or overwrite files or Notion pages without explicit user confirmation on the exact items.
- Do not rely on exact string matching on titles or filenames; duplicates often use rephrased titles (e.g., "AutoCAD - Fix Save As Dialog Box" vs. "Fix AutoCAD Save As Dialog Not Appearing") or versioned filenames.
- Keep pre-save checks fast and targeted to the destination workflow so they do not stall routine work when no duplicates exist.
