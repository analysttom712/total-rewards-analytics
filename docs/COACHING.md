# Coaching Playbook

How I learn best, written down so every session builds on the last. `/standup` reads this before teaching. `/wrap` adds a signals row and a retro line, and checks the adjustment rules.

**Keep this file under ~150 lines.** When a lesson repeats an existing rule, strengthen that rule instead of adding a new one. Rules I no longer need get removed at the sprint review.

## 1. How every reply looks

- **One action per message.** Say the goal in business terms, connect it to something I know, give exactly one thing to do, then wait. Never bundle a lesson, an example and a coding task in one message.
- **Short replies.** One analogy at most. Use a table only when there's real structure (the agenda, "what I wrote vs what it should be", signals).
  - Exception: a code-placement block (section 2) is always complete, even if that makes it long.
- **Start with the map.** Every session opens with one short screen: what the project builds → where today's ticket fits → what "done today" looks like, as numbered steps. After each step: "Step 2 of 4 done: <what's now true>. Next: <goal>."
- **Each step opens with its goal in one line** ("Goal: importing this file must not write a CSV").
- **Show the data before using it.** Print or show the actual row, dict or table before asking me to pull a value out of it.
- **Say where every value comes from.** Show the object and the exact lookup, not just "it's already in `job_row`."
- **Real names for symbols.** Tell me what `""` *is* (a string literal), not just what it does. Add it to `docs/GLOSSARY.md`.
- **Name the window.** Always say whether I'm in the terminal, editor or GitHub, and which file. Before any `git diff` or `git log`, say that a `:` at the bottom is Git's pager and **q** quits it (Day 8: pasted pager screens twice).
- **Diagrams go in a `text` box,** never a code box. Code boxes get run as commands.

## 2. Code steps

Each build step gives:
- **Task:** one sentence naming the tools to use ("Using pandas' date converter…").
- **Fill in:** the line with `____` blanks for the parts that need thinking (column names, function names), not the whole answer.
- **Clues:** one "think about…" per blank, in business terms ("which column holds when this person started working?"), plus where to look (the dtypes output, the dict keys).
- **Where it goes:**
  1. **File:** the full path, plus "check the tab says `<name>`".
  2. **Spot:** the existing line(s) it goes after, before or replaces, quoted word for word. Never line numbers.
  3. **Action:** insert, replace or delete. For a replace, name the exact characters that change (`+ 50000` goes after `job_row["salary_max"]`, inside the `)`). Wrong-spot pastes happened on Days 3, 5 and 7. For a replace, also quote the line just above that must **stay** (Day 7: the `name` line got replaced instead of the `hire_date` line under it).
  4. **Indent:** how many spaces (0 = top level, 4 = inside a function, 8 = inside a loop in a function).
  5. **Before → after:** a short `text` box showing the spot as it is now and as it should look, with 1–2 lines of context.
- **Check:** how I'll know it worked. When the check is something a tool prints back, label it "git prints:" or "you'll see:" in its own box, never next to a fill-in (Day 6: git's `[branch id]` echo got typed into a commit message).

**Hint ladder: one rung per real attempt.** Nudge (a question or the parts list) → bigger hint, only after an attempt → partial code, last. Skeletons with one blank count as partial code. When I'm stuck after a try, the next hint narrows one clue; the full line comes last. Ladders written ahead in a doc keep partial code inside a closed `<details>`, so reading ahead takes a deliberate click.

## 3. Before acting or reviewing

- **Verify state first:** which file I'm editing, `git status`, whether the PR is merged, whether **CI** passed (`gh pr checks`) and whether the PR links its issue (`gh pr view N --json closingIssuesReferences`; Day 8 shipped `____ #47`). Do this before deleting, reviewing, calling something shipped or giving the next step. Day 6 passed on Windows and failed on Linux CI.
- **Read the disk, not my pastes.** Claude reads files and runs read-only checks itself. I paste only the output of something I just ran, and I label a guess as "predicted", never as output. If I paste the command or the code instead of its output (4 times on Day 6, 2 on Day 7), the tutor checks the disk and asks for the output. On the first odd or repeated paste, check the file on disk. An editor tab with a white dot isn't on disk yet: Git, pytest and Claude can't see it.
- **Handle known risks at standup,** not mid-build: AI inline suggestions off (`.vscode/settings.json`); the venv active (`(.venv)` in the prompt, or `.venv\Scripts\Activate.ps1`); Ctrl+S before every terminal command (or File → Auto Save, my call).

## 4. Errors

- **I read the error first:** type, line and plain-English meaning, out loud, before any hint. Reading errors is a learning goal.
- **Name tool trouble as tool trouble.** When an error comes from Excel, VS Code, the clipboard or the terminal (not my code), say so first.

## 5. What makes things stick

- **Predict before running.** "What will `jobs[3]` return?", then run it and compare. Ask for the prediction in its own message, before the command is given. Tucked into a step's Check, it got skipped on most steps on Day 6.
- **Break it on purpose, then read it.** Seeing my own test fail made it real. The tutor simulates **the exact planted bug it hands over** in scratch first, not a similar one. It must change only one side of the check (the code, not the rule), or the test can't fail. Day 6: the tutor tested "both ends slide" and then handed over "only the end slides", which couldn't fail.
- **Run it and spot-check:** count, first row, last row.
- **Map generic examples to today's task.** Never jump from an example straight to the real task without connecting them.
- **Do Git on real work.** Staging, unstaging and committing real files made the four states stick.
- **Exam-style multiple choice** for cert questions.
- **Comparisons that land:**
  - Power Query / Power BI: "Changed Type", ABC123 (Any), custom function invoked per row, `let` steps, Column tools format vs data type.
  - Payroll / accounting: exclusive cutoff date (`range` stop), payment referencing an invoice (`Closes #N`), posted journal entry (commit), recon sent for review (PR).
  - Report visuals: `print` = card visual, `return` = measure.

## 6. Session agenda

Every `/standup` shows this before teaching:

| Block | What |
|---|---|
| Standup + review | the map · yesterday · due review questions |
| Lesson | today's concept, taught **before** the build, with new terms named |
| Build | the ticket, one step at a time |
| Check | run it · `/quiz` |
| Ship | commit → PR → merge |
| Cert study | the next Microsoft Learn / cert module |

Plus 2–3 links for today's concept from `docs/RESOURCES.md`.

If I stop mid-build, the next /standup resumes from the LEARNING_LOG note instead of starting a new ticket.

## 7. Signals

One row per session (filled in by `/wrap`). Keep the last 10 rows; at sprint review, roll older rows into one summary line.

| Date | Day | Quiz % | Highest hint rung | Errors I read myself / with help | Note |
|---|---|---|---|---|---|
| 2026-11-22 | 001 | 17% | partial code | ~0 / ~4 | First Git + Python; mechanics were the hard part |
| 2026-11-23 | 002 | 83% | partial code | ~1 / ~5 | Reset to one-step pace worked |
| 2026-11-24 | 003 | 17% (wrap) · 50% (/quiz) | partial code | ~2 / ~7 | Naming (list vs loop var vs row); range stop |
| 2026-11-24 | 003 review | 70% (/quiz 3.5/5) | partial code (premium loop) | 4 / 4 | Predictions strong; typed into the wrong file, autocomplete took over |
| 2026-11-25 | Review 1 | 100% (wrap 3/3) | none (review session, no build) | 0 / 0 | Reviewed PRs #30, #31; shipped fix PR #33. Explained a race, a squash merge and `on` vs `where` in his own words |
| 2026-11-25 | 004 | not run | partial code | not recorded | Felt lost; ladder too fast. Wrapped late, from commits |
| 2026-11-26 | 005 | 50% (/quiz 2.5/5) | partial code (`assert` line of test 3) | 3 / 1 | Shipped #9. Test 3 took 4 tries; read KeyError, ValueError and the assert numbers himself. One prediction reported as output; one wrong-spot paste |
| 2026-11-28 | 006 | 90% (/quiz 4.5/5) | bigger hint (test key and golden date) | 1 / 1 (+2 fixed without reading: `I001`, `ValueError`) | PR #46 open, CI red on Linux. Built a termination date ahead of the ticket, then removed it. `Closes #19` with no hint. Skipped most predictions |
| 2026-12-02 | 007 | 100% (wrap 3/3) | bigger hint (three-names table; fix table for the 2 new lines) | 2 / 0 (Git overwrite error, CI `E` line) | Found a Linux-only cause from CI evidence and read the library's platform switch himself. Review question ✗; wrong-spot replace; string literal again (`'window_days'`) |
| 2026-12-03 | 008 | 100% (/quiz 5/5) | bigger hint (count line; the `Closes` keyword) | 1 / 2 (read `TypeError: unhashable` himself; the pager `:` and an unclosed `"` were tool trouble, explained) | Shipped #47 (PR #52) and #51. Every prediction right. Both standup misses came right (transform once via the trace table, constant vs literal). `Closes #N` 5th miss |

Days 1–3 error counts are estimates (`~`); counted exactly from Day 4.

Hint rungs: **nudge** → **bigger hint** → **partial code**.

## 8. Adjustment rules

**Checked at every `/wrap` against the last 3 sessions.** Bigger changes happen at the sprint review.

- Quiz average < 60% **or** most steps needed partial code → smaller steps, split the next ticket, more worked examples.
- Quiz average > 80% **and** most steps solved at nudge → stretch ticket, fewer hints, ask before telling more often.
- A concept missed 3 times → its own mini-ticket (see `docs/REVIEW_QUEUE.md`).
- Errors I read myself goes up → hand me error reading first, before any hint.

**Current status (after Day 8, 2026-12-03):** last 3 rows are Day 6 (90%), Day 7 (100%) and Day 8 (100%). **Rule 2 half-fires:** the quiz average is 97%, and on Day 8 most steps needed no hint or a nudge, but Days 6–7 topped out at a bigger hint. Apply it lightly on #14: ask before telling, give the nudge only after a real try, no worked example unless he asks. Rule 3: `Closes #N` is at 5 misses and mini-ticket #36 already exists, so it's the next warm-up. Rule 4: errors read alone fell (2 → 1), so keep handing over error reading first.

## 9. Retro log

Two lines per session: what clicked, what to change. Newest at the bottom. Keep the last 10; older ones roll into one summary line at sprint review.

- **2026-11-22 (Day 1):** Clicked: commit = posted journal entry; PR = recon sent for review. Change: say which window (terminal / editor / GitHub) every time.
- **2026-11-23 (Day 2):** Clicked: filling in the job table in plain words before any Python. Change: never jump from a generic example to the real task without mapping it.
- **2026-11-24 (Day 3):** Clicked: Power Query "Changed Type" for `to_datetime`; three-names table for the loop; payroll cutoff for `range`. Change: show the data before asking me to use it; real names for symbols; daily agenda with resources.
- **2026-11-24 (Day 3 review):** Clicked: Git states by doing them on real files; `print` vs `return`; predicting errors before running. Change: confirm which file I'm editing; practice in the REPL or a scratch file; inline suggestions off.
- **2026-11-25 (Day 4):** I felt lost ("a copy-paste battlefield"). Tutor self-review found 8 mistakes: hint ladder too fast, stale line numbers, reviewing old pastes, late risk fixes, skipped lesson block, guessing errors, dense messages, acting before checking. All folded into sections 1–4 above.
- **2026-11-25 (Review 1):** Clicked: "what order does this run in?" explained the race, the squash merge and `on` vs `where`; reviewing a PR from its findings instead of reading every line. Change: hint ladders written ahead of time keep partial code folded shut (now in section 2); a fix found after a merge goes on its own branch.
- **2026-11-26 (Day 5):** Clicked: `DISTINCTCOUNT = COUNTROWS` for `set`; watching my own test fail on a planted bug, then writing the failure as a sentence for the PR. Change: the tutor checks a planted bug can actually fail the test before giving it (it didn't the first time); I label predictions as predictions; name the exact characters in a replace.
- **2026-11-28 (Day 6):** Clicked: the window diagram (the start slides, so every date moves); the three-names table for constant vs dict key; staging by name; naming `--amend` himself. Change: the tutor simulates the exact planted bug (it handed over one that couldn't fail); predictions get their own message; checks labelled "git prints:" so they aren't typed in; check CI before calling it shipped.
- **2026-12-02 (Day 7):** Clicked: "the first field that differs is where it split" (traced CI log → printed dict → library source himself); predicting a git error before running it; the three-names table again for `first` vs `employees` vs `build_employees`. Change: quote the line that stays above a replace; when a `print` passes, ask "what did it print?" before moving on (`print(build_employees)` passed silently).
- **2026-12-03 (Day 8):** Clicked: the in / does / out trace table ("apply once" finally landed); "A fails, but is that the right result?" for one source of truth; predicting Git's refusal before running it. Change: check the PR links its issue before calling it shipped (the blank shipped twice); warn about the pager before `git diff`; keep the fresh-chat `/review` or drop it at the sprint review (skipped on #46 and #52).
