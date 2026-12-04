# Review Queue

Spaced repetition for every concept I've been taught. `/standup` and `/quiz` ask what's **due**; `/wrap` and `/quiz` move items between boxes.

**How the boxes work**

| Box | Review again in | Move up when | Move down when |
|---|---|---|---|
| 1 | next session | ✓ → box 2 | ✗ or ½ → stays in box 1 |
| 2 | 2 days | ✓ → box 3 | ✗ or ½ → box 1 |
| 3 | 4 days | ✓ → box 4 | ✗ or ½ → box 1 |
| 4 | 7 days | ✓ → box 5 | ✗ or ½ → box 1 |
| 5 | 14 days | ✓ → **retired** (move to the bottom table) | ✗ or ½ → box 1 |

Rules: ask due items oldest-first, misses before new items, at most 3 review questions per session outside `/quiz`. A concept that hits ✗ three times gets its own mini-ticket.

## Active

| Concept | Box | Last seen | Result | Misses | Next due | Where taught | Question |
|---|---|---|---|---|---|---|---|
| `range(a, b)` stops before `b`; stop − start = count | 2 | 2026-11-24 | ✓ | 2 | 2026-11-26 | Day 3 | Predict the output: what does `list(range(5, 8))` return, and how many items is that? |
| `Closes #N`: exact form (`Closes #12`, nothing between keyword and `#N`), goes in the PR body, closes on merge | 1 | 2026-12-03 | ✗ | 5 | 2026-12-04 | Day 1–3 | Does `fixes issue #19` in a PR body close #19 on merge? Write the line that does. (Day 8 ✗: wrote `PR #47` in #52's body; `closingIssuesReferences` came back empty) |
| `object` / `str` dtype (text, pandas 3 says `str`); `pd.to_datetime` = "Changed Type" | 2 | 2026-11-24 | ✓ | 1 | 2026-11-26 | Day 3 | |
| `to_csv(index=False)`: why (no junk index column) | 2 | 2026-11-24 | ✓ | 1 | 2026-11-26 | Day 3 | |
| `return`: Python needs it, R doesn't; `print` shows, `return` hands back (else `None`) | 3 | 2026-12-03 | ✓ | 5 | 2026-12-07 | Day 3 + review | Predict the output: a function's only line is `print(5)`. You run `x = f()`. What shows on screen, and what is in `x`? |
| List by position `[0]` vs dict by name `["name"]` (position ≠ value inside) | 2 | 2026-11-28 | ✓ | 2 | 2026-11-30 | Day 3 + review | `employee = {"salary": 104572}`; what does `employee[0]` raise, and how do you get the salary? |
| `git switch` (go to) vs `git switch -c` (create) | 2 | 2026-11-24 | ✓ | 1 | 2026-11-26 | Day 2 | |
| `.gitkeep` = lets Git track an empty folder | 2 | 2026-11-24 | ✓ | 1 | 2026-11-26 | Day 1 | |
| Import groups: built-in / pip / my files | 1 | 2026-11-24 | new | 0 | 2026-11-25 | Day 3 | |
| `Path(...).mkdir(parents=True, exist_ok=True)` | 1 | 2026-11-24 | new | 0 | 2026-11-25 | Day 3 | |
| Store dates as ISO `YYYY-MM-DD`; MM-DD-YYYY is display | 1 | 2026-11-24 | new | 0 | 2026-11-25 | Day 3 | |
| `git add` is a snapshot: a file can be staged **and** modified at once | 1 | 2026-11-24 | ½ | 1 | 2026-11-25 | Day 3 review | |
| `git restore --staged` (unstage, keep edits) vs `git restore` (discard edits) | 1 | 2026-11-24 | new | 0 | 2026-11-25 | Day 3 review | |
| Lookup errors: `IndexError` (position) / `KeyError` (key) / `TypeError` (wrong kind) | 2 | 2026-11-28 | ✓ | 1 | 2026-11-30 | Day 3 review | |
| Apply a transform once (`annual_premium(monthly)`, not `(monthly * 12)`); call with `()` | 2 | 2026-12-03 | ✓ | 3 | 2026-12-05 | Day 3 review | `monthly = 450`; what does `annual_premium(monthly * 12)` return, and what's the fixed call? (Day 7: answered 5400, the value going *in*. Day 8 ✓: in 5,400 → ×12 → out 64,800, after a trace-table prompt; first reply gave only the fix) |
| Type hints: input inside `()`, output after `->` | 2 | 2026-11-24 | ✓ | 1 | 2026-11-26 | Day 3 | In `def make_employee(employee_id: int) -> dict:`, which part describes the input and which describes the output? |
| Branch vs `main`: commits on a branch don't change `main` | 2 | 2026-11-23 | ✓ | 1 | 2026-11-25 | Day 1–2 | |
| Lists count from 0; `[-1]` = last | 3 | 2026-11-24 | ✓ | 0 | 2026-11-28 | Day 2 | |
| Seed: same order of random calls → same output | 2 | 2026-11-23 | ✓ | 0 | 2026-11-25 | Day 2 | |
| Higher grade → higher pay range (no inversions) | 2 | 2026-11-24 | ✓ | 0 | 2026-11-26 | Day 2 | |
| Lost update: two threads read the same old file, the last write wins; a lock makes read-change-write take turns | 2 | 2026-11-25 | ✓ | 0 | 2026-11-27 | Review 1 | |
| Squash merge = one new commit on `main`; `git branch -d` refuses (it checks history), so compare contents, then `-D` | 2 | 2026-11-25 | ✓ | 0 | 2026-11-27 | Review 1 | |
| Left join: an as-of rule in `where` drops unmatched rows (acts like inner); in `on` keeps them with NULLs | 2 | 2026-11-25 | ✓ | 0 | 2026-11-27 | Review 1 | |
| Golden values: type the expected answer in by hand, don't recompute the formula in the test | 1 | 2026-11-25 | new | 0 | 2026-11-26 | Review 1 | |
| A key built from text that gets edited (a hash of the wording) breaks the join when the text changes; use a stable ID | 1 | 2026-11-25 | new | 0 | 2026-11-26 | Review 1 | |
| A fix found after a PR merged goes on a new branch from `main` and its own PR | 1 | 2026-11-25 | new | 0 | 2026-11-26 | Review 1 | |
| `len(set(ids)) == len(ids)`: uniqueness check (DAX `DISTINCTCOUNT = COUNTROWS`) | 2 | 2026-11-26 | ✓ | 0 | 2026-11-28 | Day 5 | |
| Chained comparison `a <= b <= c` = SQL `BETWEEN` (ends included) | 2 | 2026-12-03 | ✓ | 0 | 2026-12-05 | Day 5 | |
| False pass: an `assert` inside an `if` that never matches runs 0 times, so "passed" checked nobody | 3 | 2026-12-03 | ✓ | 1 | 2026-12-07 | Day 5 | A salary test joins on the wrong key and reports `1 passed`. How many salaries did it check, and what should you ask of any perfect result? |
| Break it on purpose: plant the bug in the code, not in the rule it's checked against (else both move and the test can't fail) | 1 | 2026-11-26 | new | 0 | 2026-11-27 | Day 5 | |
| `git commit --amend`: replaces the last commit with a new ID; only before pushing | 2 | 2026-11-28 | ✓ | 0 | 2026-11-30 | Day 5 | |
| Unsaved editor changes (white dot) aren't on disk; Git and pytest only see saved files | 1 | 2026-11-26 | new | 0 | 2026-11-27 | Day 5 | |
| pytest finds `test_*.py` files and `test_*` functions; `assert` = the check | 1 | 2026-11-25 | new | 0 | 2026-11-27 | Day 4 | |
| Main guard `if __name__ == "__main__":` stops code running on import | 1 | 2026-11-25 | new | 0 | 2026-11-27 | Day 4 | |
| As-of window: pin both ends with constants (`EARLIEST_HIRE`, `AS_OF`); Faker's date = window start + seeded offset, so moving the start moves every date and the golden test fails | 1 | 2026-11-28 | ✓ | 0 | 2026-11-29 | Day 6 | `EARLIEST_HIRE` changes from 2016-11-01 to 2017-01-01 and no test is touched. Does the golden hire-date test pass or fail, and why? |
| Constant name vs string literal: `start_date=AS_OF` (the date) vs `start_date="AS_OF"` (the text, Faker `ParseError`) | 2 | 2026-12-03 | ✓ | 2 | 2026-12-05 | Day 6 (missed again Day 7: `random_int(0, 'window_days')`) | What's wrong with `fake.date_between(start_date="EARLIEST_HIRE", end_date="AS_OF")`? Write the fixed line. |
| `git push -u origin <branch>`: links local to remote once, then plain `git push` / `git pull` | 1 | 2026-11-28 | ✓ | 0 | 2026-11-29 | Day 6 | |
| `Get-FileHash`: SHA-256 fingerprint of a file's exact bytes; same hash = identical file | 1 | 2026-11-28 | new | 0 | 2026-11-29 | Day 6 | You run the generator Monday and Tuesday and both hashes match. What does that prove, and what would one changed comma do to the hash? |
| `ModuleNotFoundError` for an installed package = the venv isn't active; `.venv\Scripts\Activate.ps1`, look for `(.venv)` | 1 | 2026-11-28 | new | 0 | 2026-11-29 | Day 6 | |
| Slice `[1:25]` returns a list; position `[0]` returns one item | 1 | 2026-11-28 | new | 0 | 2026-11-29 | Day 6 | `build_employees(1)[1:25]`: what comes back, and why does `["hire_date"]` on it fail? |
| A date plus a plain number is a `TypeError`; add a `timedelta(days=1)` | 1 | 2026-11-28 | new | 0 | 2026-11-29 | Day 6 | |
| `ruff check` (linter: errors like `I001`, `F841`) vs `ruff format` (formatter: spacing, blank lines) | 1 | 2026-11-28 | new | 0 | 2026-11-29 | Day 6 | |
| pytest captured stdout: `print` in a test shows only when that test **fails** (`Captured stdout call`) | 1 | 2026-12-02 | ✓ | 0 | 2026-12-03 | Day 7 | You add `print(first)` to a passing test. Where does the dict appear, and what would make it show? |
| Systematic debugging: reproduce → gather evidence where it fails → the **first field that differs** (in the order it's computed) is where two runs split | 1 | 2026-12-02 | new | 0 | 2026-12-03 | Day 7 | Windows and Linux agree on job and name, differ on hire date and salary. Which step do you inspect first, and why not salary? |
| Fix the cause, not the symptom: a golden value that's one machine's answer isn't golden; don't change the expected number to turn CI green | 1 | 2026-12-02 | ✓ | 0 | 2026-12-03 | Day 7 | |
| `runs-on: ubuntu-latest` = the runner's operating system (GH-900: GitHub Actions) | 1 | 2026-12-02 | ✓ | 0 | 2026-12-03 | Day 7 | |
| A library can branch on `platform.system()`: Faker draws dates with `randint` on Windows, `uniform` on Linux, so the same seed gives a different date | 1 | 2026-12-02 | new | 0 | 2026-12-03 | Day 7 | |
| `date - date` → a `timedelta`; `.days` reads it as a whole number; `date + timedelta(days=n)` = n days later (DAX `DATEDIFF` / `DATEADD`) | 1 | 2026-12-02 | new | 0 | 2026-12-03 | Day 7 | What does `(date(2026, 11, 1) - date(2026, 10, 1)).days` return, and what type is it? |
| A variable made inside one function doesn't exist in another (`employees` in the salary test isn't visible in the hire-date test) | 1 | 2026-12-02 | new | 0 | 2026-12-03 | Day 7 | |
| `git switch` refuses when your uncommitted edits would be overwritten: commit them (or stash) first. A new branch from the same commit (`-c`) is always allowed | 2 | 2026-12-03 | ✓ | 0 | 2026-12-05 | Day 7 | Local `main` is behind and your lesson plan has uncommitted edits. What does `git switch main` do, and why? (Day 8 ✓, predicted before running) |
| `on: pull_request` fires on opened / synchronize (new push) / reopened; editing the body, labels or comments don't re-run it (GH-900: Actions triggers) | 1 | 2026-12-03 | ✓ | 0 | 2026-12-04 | Day 8 | PR #52's CI never started. Name two things you can do to fire the workflow again, and one that won't. |
| Import several names from one module (`from hello_employee import AS_OF, EARLIEST_HIRE, build_employees`): the rule's dates live in one place, the test reads them | 1 | 2026-12-03 | new | 0 | 2026-12-04 | Day 8 | `AS_OF` moves to 2027-02-01. A test with the dates typed in vs one that imports them: which gives a false alarm on a Jan 2027 hire? |
| `set()` needs hashable items: numbers and strings work, dicts don't (`TypeError: unhashable type: 'dict'`); uniqueness checks go on the ID column | 1 | 2026-12-03 | new | 0 | 2026-12-04 | Day 8 | Why does `len(set(employees))` raise but `len(set(ids))` works? |
| `origin/main` = your copy of GitHub's `main` as of the last fetch; `git switch -c <new> origin/main` branches from it when local `main` is stale | 1 | 2026-12-03 | new | 0 | 2026-12-04 | Day 8 | |
| Git's pager (`less`): a `:` at the bottom means it's waiting; Space scrolls, `q` quits | 1 | 2026-12-03 | new | 0 | 2026-12-04 | Day 8 | |
| A 5xx error or a run that never starts = the provider's side: check the status page before changing your code | 1 | 2026-12-03 | new | 0 | 2026-12-04 | Day 8 | |

## Retired (✓ at box 5)

| Concept | Retired on |
|---|---|
| | |
