# Working in this skills repo

This repo is the shared skill set for every AI Ozil uses. Keep it consistent so all of them keep loading it.

## Rules

1. **One skill = one top-level folder** named exactly like the skill, holding `SKILL.md`. Never nest skills in category folders: AIs look for `<folder>/SKILL.md` at the top level.
2. **`SKILL.md` frontmatter** must have `name` (same as the folder) and `description` (what it does and when to use it).
3. **Self-contained.** A skill's references, scripts and assets live inside its own folder. Don't share files between skills.
4. **English only** for all content, file names and descriptions.
5. **No secrets.** Never commit API keys, tokens, passwords or account numbers. Point to where a secret is kept instead.
6. **Update the index.** After adding, removing or changing a skill, edit `skills.json` (area, owner, updated date, one-line summary) and run `python scripts/build_index.py`. It must print `OK`.
7. **Built-in Anthropic skills** (`owner: anthropic`) are backup copies. Refresh them from Claude; don't edit them here.
8. **Removed skills stay removed.** Skills listed under `removed` in `skills.json` were deleted on purpose. Never add them back, even if they still exist in Claude or another AI; the check script fails if one returns.
9. **Branch and pull request.** Don't push straight to `main`; every AI reads it. Open a pull request so Ozil can review it first.

## Areas

`mep`, `workflow`, `brand-design`, `writing-prompts`, `anthropic-built-in`. Add a new area in `skills.json` only when a skill fits none of these.
