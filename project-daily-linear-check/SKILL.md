---
name: "project-daily-linear-check"
description: "Set up a daily 4:45 PM check, run from a Claude project's main chat, that writes the project's chat work into its Linear project before the 5:45 PM Daily schedule sync."
---

# Project daily Linear check

Ozil (MEP engineer) wants every Claude project he works in to keep its Linear project up to date from that day's chats. One master task, "Daily schedule sync" at 5:45 pm Cairo, is the link between all projects. It can't read Claude project chats, so it reads each project's work from Linear. It does the full Linear sync for ALL projects: due dates and pacing, milestones, relations, Google Calendar, daily recaps and the Gemini snapshot Doc. Each project only needs a small daily check that turns its own chats into Linear updates before the master runs.

## Where the check must run (learned 15 Nov 2026)

The check must run from the project's MAIN CHAT (the coordinator), not from a thread. A scheduled task bound to a thread fails in two ways:
- It won't fire while its thread is resolved ("project thread is resolved").
- When it does fire, it runs in a new session that can only post. It has no read_project_chat, list_threads, read_thread or Linear, so it can't do its job.

The main chat has the chat-reading tools. So the main chat owns the daily schedule, and each day at 4:45 pm it starts a new thread that does the work in the prompt template below. That thread has the chat tools and Linear.

## Steps

1. Find the matching Linear project in team Ozil (key OZI). Use list_projects and match the Claude project's name. If more than one matches, or none, ask Ozil with a choice card. Add the option "Other, I'll type it".
2. Check list_triggers so you don't add a second check for the same project. If an old thread-bound check exists (from before 15 Nov 2026), tell Ozil it can't read the chats, and ask with a choice card whether to delete it once the new one is set.
3. Set up the daily run from the main chat:
   - If you are the main chat (coordinator): Project settings has no scheduled-tasks option (found 15 Nov 2026), so use one-shot self-reminders (send_later) instead of a repeating schedule. Book one reminder for each of the next 7 days at 4:45 pm Cairo (at = "<date>T16:45:00[Africa/Cairo]"), named "<Project name> daily Linear check". The 7th day's reminder also books the next 7 days, so it repeats every week. Daily runs must NOT book extra reminders (that makes duplicates). If one run fails, the other days still fire. On each run, start a new thread titled "Daily Linear check <date>" with the prompt template below, project names filled in.
   - If Ozil writes "sync Linear", run the check right away the same way.
   - If you are a thread: you can't create it yourself. Send the main chat (message_coordinator) the request above with the filled-in prompt template, and attach Ozil's message asking for it.
   - Never bind the check to a thread's session.
4. Save one line to project memory: the task name, its time, that it runs from the main chat as weekly-booked reminders, which days are booked, and the Linear project it updates.
5. Tell Ozil in simple English, in 1 or 2 lines, that the check is set and when it first runs.

## Prompt template

Daily run, 4:45 PM Cairo: <Project name> daily Linear check (started by the main chat as a new thread).

The master task "Daily schedule sync" runs after you, at 5:45 PM Cairo. It is the link between all projects and sees your work only through Linear. It owns Google Calendar, daily recaps (project status updates) and the Gemini snapshot Doc. Do NOT touch those. Since 16 Nov 2026 (Ozil's request), you also organize this project in Linear: milestones, timing, relations and labels. The master sync builds on what you set and should not undo it. You own the following.

1. Read the work since your last run, not just today. Read the project chat (read_project_chat) and every thread active since your previous run: list_threads with since = yesterday 4:45 PM Cairo (24 hours back), then read_thread. If the previous daily check thread is older than that (for example a missed day), go back to the time of its last reply instead. This window catches Ozil's evening and late-night work, which happens after the 4:45 run and has no fixed time or length; work from last night belongs to this run. These chats are the source of truth for what was worked on, finished or started. Ignore the earlier daily check threads' own replies. Before changing or creating anything, read the existing "check-in:" comments and don't log the same work twice (a chat open across two days can appear in two windows). If nothing was worked on since the last run, change nothing and say so in one line.
2. Update the Linear project <Linear project name> (team Ozil, key OZI):
   - Ozil said the work is finished: set the issue Done. For design work, Done means design and calculations are both finished.
   - Ozil resolved a work thread himself (list_threads shows it resolved, and the resolve came from Ozil, not from Claude): treat that as "finished". Set every Linear issue that thread worked on to Done, even if an earlier choice in the thread said to wait for review. A resolve is newer than that choice. Don't count the daily check threads themselves, which Claude resolves on its own.
   - Ozil reopened a thread that was resolved before and left it open (list_threads shows it open again): the work isn't finished anymore. Move every issue that thread worked on out of Done to the status that matches how far the chat got. Add a check-in comment saying the thread was reopened.
   - Not finished: leave the issue, or move it to the status that matches how far it got.
   - Partly finished (Ozil, 17 Nov): when an existing issue has some parts done and some still to do, do NOT split it into new issues or sub-issues. Keep the one issue, move its status to match, and add a check-in comment listing what is done and what is left.
   - No issue yet: search for a duplicate first. If there is none, create the issue. Use a short verb-first title and a plain-English description (who asked and when, why it matters, what to do). Add an estimate in points (1 point = 1 hour; write "judgment, not sourced" if guessed) and a discipline label (Plumbing, HVAC, Fire). Set the milestone and timing as described below. Assign every new issue to Ozil (assignee "me"), so it shows in his My issues view.
   - Any issue in the project you touch that has no assignee: assign it to Ozil ("me").
   - Add a comment "<date> check-in: ..." to every issue you change or create. This is how the master sync sees your work.
   - Milestones: put every issue in the milestone that fits its stage of work (for example BOQ review, consultant approvals, model fixes, shop drawings). If no milestone fits, create one with a short clear name. Don't create a milestone for a single small issue. Give a milestone a target date only if Ozil gave one; otherwise write "date not confirmed" in its description.
   - Timing: set due dates and order from how Ozil is actually working in the chats (what he is on now goes first, what waits on the consultant or on another issue goes after). Use only dates Ozil said or asked for, or a date that follows directly from one he confirmed. Otherwise leave it empty and write "date not confirmed". If Ozil's pace shows a date he set will slip, don't move it yourself; ask him with a choice card.
   - New work pushes old dates (Ozil, 16 Nov): when new issues take time slots that older issues already had, move the older issues' due dates later so they come after the new ones, keeping their order and length. Base it on the points estimates (1 point = 1 hour). List every date you moved in the reply and in a check-in comment on each issue.
   - Relations: add "blocked by" links when one issue can't start until another is done (for example drawings waiting on a consultant approval). Link related and duplicate issues instead of merging.
   - Labels: keep discipline labels (Plumbing, HVAC, Fire) plus On hold and Postponed. Create a new label only when several issues share a type the existing labels don't cover (for example BOQ, Consultant comment). Check list_issue_labels first so you don't make near-duplicates.
   - Tidy up: set priority from what Ozil said is urgent, use sub-issues only for brand-new work, never to split an existing issue (Ozil, 17 Nov), keep statuses true to the chats, and use any other Linear feature that makes the project easier to read. The goal is a project Ozil can open and understand at a glance, not a messy list.
   - Skip issues labeled "On hold" unless today's chats say the work restarted. Never invent dates. Never delete or archive. List duplicates for Ozil and don't merge them.
3. Update the project description. Put a new "Current status — <date>" section on top, built only from the chats in this window, and move the old one under "History". Keep the Remaining, Completed and Design assumptions (not approved) lists current. Keep the summary to 1 or 2 lines.
4. Reply to Ozil in this thread in simple English, short enough for a phone screen, with what you changed. Ask any questions with choice cards, always with the option "Other, I'll type it".

If Linear or the chat-reading tools are unreachable, change nothing and tell Ozil in one line what is missing.

When the work is done, resolve this thread. That's safe, because the schedule lives in the main chat, not in this thread.