---
name: verification-loop
description: Use for any non-trivial deliverable (code, scripts, PLC/automation logic, engineering calculations, sizing, spreadsheets, reports) before calling it done. Runs a check → fix → re-check loop against observable evidence, project-specific manual checks, and an independent second-method/grader pass, then a final evidence gate: no completion claim without fresh evidence from this turn. Also use when the user says "verify", "double-check", "make sure it works", or "check your work".
allowed-tools:
- Read
- Edit
- Write
- Grep
- Glob
- Bash
---

# Verification Loop

Based on the Claude Code team's verification-loop practice. It is the **loop**
that gets the work to a state worth claiming, and it ends with its own **final gate**
(Step 6: no claim without fresh evidence).

**Core idea:** Verification is not a single check at the end. It is a cycle:
`gather context → act → verify → (fail? fix and loop) → pass → gate → report`.
The goal is for you to catch and fix your own mistakes so the user only sees
work that has already survived the checks.

## Step 0 — Define "done" before starting

Before producing the deliverable, write down (briefly, in your reply or a scratch note):

1. **Acceptance criteria**: what must be true for this to be correct. Pull them from
   the request, any spec/requirements file, CLAUDE.md, or DESIGN.md in the project.
2. **The verification method for each criterion**: what observable thing will prove it
   (a command, a test, a recalculation, a screenshot, a reference value).
3. **Known manual checks**: anything the user habitually corrects or checks by hand.
   Check `CLAUDE.md` and `.claude/verification-checks.md` (if present) for a project
   list. These are the most valuable checks, because generic tools miss them.

If you can't name a way to verify a criterion, say so up front instead of hiding it at the end.

## Step 1 — Run the deterministic signals

Run whatever the environment provides and read the full output:
- Code: build, type-check, lint, unit tests. Use the exact commands in CLAUDE.md if listed.
- Spreadsheets: recalculate and scan for errors (#REF!, #DIV/0!, #VALUE!, circular refs).
- Documents: required sections present, numbers match their sources.

## Step 2 — Observe the real behavior end-to-end

Static checks are not enough. Make the thing actually run and look at what happens:
- Code/apps: run it (or `/verify` / `/run` if available), exercise the changed path,
  and try edge cases (empty input, zero, negative, max limits, bad units, missing file).
- UI: open it and screenshot it; check it against the requirements, not just "it loads".
- Scripts/automation: run on a realistic sample and inspect the actual output file.

## Step 3 — Engineering & calculation checks (apply when numbers are involved)

For technical/engineering deliverables, treat these as mandatory manual checks:

| Check | How |
|---|---|
| **Units** | Carry units through every step; confirm the result's units are dimensionally correct (e.g. kW vs kVA, bar vs m head, A vs mA). |
| **Independent second method** | Recompute key results a different way: a short Python script, a hand formula, a rule of thumb, or a table/chart value. They must agree within a stated tolerance. |
| **Sanity bounds** | Is the magnitude physically plausible? (Motor efficiency 0.85–0.97, pump velocity in pipes ~1–3 m/s, power factor ≤ 1, etc.) Flag anything outside typical ranges. |
| **Inputs & assumptions** | List every assumed value (safety factors, ambient temp, diversity, fluid properties). Unstated assumptions = unverified result. |
| **Standards/codes** | If a standard applies (IEC, NEC, ASHRAE, ISO, local code), cite the clause/table used, and say clearly when you couldn't confirm it. |
| **Boundary/limit cases** | Test the calc at min/max operating points, not only the nominal point. |
| **Selection margin** | Check that the selected equipment covers the calculated value, rounded up to the next standard size with the right margin. |

## Step 4 — Independent review (grader pass)

Review the deliverable as a skeptical reviewer would, separately from the author:
- Re-read the original request and acceptance criteria **line by line**; mark each ✅ / ❌ / ⚠️.
- If subagents are available and the work is substantial, have a separate agent grade it
  against the criteria (it hasn't seen your reasoning, so it won't share your blind spots).
- Where installed and relevant, chain: `/code-review` (bugs) → `/simplify` (cleanup) →
  this loop's checks.

## Step 5 — Loop

If any check fails:
1. Fix the root cause (not just the symptom).
2. **Re-run every check the fix could affect**, not only the one that failed.
3. Repeat. Cap at ~3 full iterations; if it still fails, stop and escalate to the user
   with what failed, what you tried, and your best hypothesis. Don't keep tweaking
   until something happens to pass.

## Step 6 — Final gate

Before you say it's done, apply this rule yourself: no completion claim without
**fresh** evidence from this turn. Re-run the decisive check now (command,
recalculation or screenshot) and quote its result; evidence from earlier in the
session doesn't count.

## Step 7 — Report with evidence

End with a short verification summary:
- **Verified:** each criterion + the evidence (command output, recalculation result, screenshot).
- **Not verified / assumptions:** anything you couldn't check, stated plainly.
- **Iterations:** what failed along the way and how it was fixed (one line each).

Never write "should work", "looks correct", or "done" without the evidence next to it.

## Capturing new checks (make the loop smarter over time)

When the user corrects something you could have caught, propose adding it as a one-line
rule to `.claude/verification-checks.md` in the project (create it if missing), e.g.:
- "Cable sizing must include derating for grouping and ambient temperature."
- "All pump calcs report head in meters AND bar."
- "Never drop a DB column without a backfill step."

Ask before writing the file. Next time, Step 0 picks the rule up automatically.
