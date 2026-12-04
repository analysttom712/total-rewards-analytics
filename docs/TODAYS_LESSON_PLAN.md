# Today's Lesson Plan

Today plus the next **2 sessions**, always planned ahead. Each day has the goal, the agenda, an in-depth **deep dive**, a **do-it-yourself** path with hidden checkpoint answers, the review items due, resources, and "done when".

**How to use it:** open with **Ctrl+Shift+V** and click a day. If I'm not around, follow the *Do it yourself* section step by step: try each checkpoint before opening its answer. `/standup` rolls this forward every session; `/wrap` marks what got done.

---


<details>
<summary><b>📍 TODAY · Thu Dec 3 · Day 8 · Issue #47: every hire date falls inside the as-of window</b></summary>

> **#19 is closed.** PR #46 merged Dec 3 (CI green on Linux) and #19 closed, but it merged **without** a `/review` in a new chat. Worth a one-line note in the sprint review, no action today. Your working copy is still on `day7-notes`, which doesn't have the #46 code: step 0 moves you to `main`.

<details>
<summary>🎯 Goal and why it matters</summary>

The manager's ask: *nobody in a file run as of Nov 1 can show a hire date after Nov 1, or before the company's records begin.* #19 pinned the window; nothing yet tests that every employee lands inside it. This is a **range rule** over a whole table: the same idea as dbt's `accepted_range` test in Phase 3, and the recon check "no transaction dated after period end".

Small ticket (0.5 session). It reuses three things you already have: the constants, the chained comparison from test 3, and the "how many did it check?" guard against a false pass.

</details>

<details>
<summary>🗓 Agenda</summary>

| Block | What |
|---|---|
| Standup + review | the map · 1 due review question |
| Lesson | importing constants from a module (one source of truth) · a range rule over every row |
| Build | import the constants → test loops all 25 → count check → break it on purpose |
| Check | pytest, ruff, `/quiz` |
| Ship | PR with `Closes #47` → `/review` in a new chat → merge |
| Cert study | GH-900: *Collaboration features* (issues) |

</details>

<details>
<summary>📚 Deep dive: one source of truth for a rule</summary>

**Import the constant, don't retype the date.** If the test said `date(2026, 11, 1)` and someone later moved `AS_OF`, the test would check the old date and still pass. Importing `AS_OF` from the generator means the rule lives in one place. Report analogy: every page reads "Period end" from the cover-page parameter, never a typed date.

```text
from hello_employee import AS_OF, EARLIEST_HIRE, build_employees
```

One `import` line can bring in several names, separated by commas. Once imported, `AS_OF` is a **name** (no quotes). `"AS_OF"` with quotes is a **string literal**: five letters of text, not a date (Day 6 and 7 misses).

**A range rule over every row.** Test 3 already does this for salaries: `job["salary_min"] <= e["salary"] <= job["salary_max"]`. Same shape, different columns. SQL version: `where hire_date not between :earliest and :as_of` should return 0 rows.

**Inclusive ends.** `fake.random_int(0, window_days)` can return `window_days` itself, so a hire *on* `AS_OF` is possible. `<=` on both ends allows it, like SQL `BETWEEN`.

**Guard against a false pass.** A loop over an empty list runs 0 times and "passes". Counting what you checked (`len(employees) == 25`) proves the rule saw everyone.

**Today's real data (tutor check, Dec 3, `main` at `ef5b67d`):** 25 employees, earliest hire 2017-05-07, latest 2026-10-03. All inside the window.

</details>

<details>
<summary>🛠 Do it yourself</summary>

Windows: **terminal** = the VS Code terminal at the repo root. Check `(.venv)` at the start of the prompt (if not: `.venv\Scripts\Activate.ps1`). Ctrl+S before every terminal command.

0. **Goal: start from the code #46 merged.** Terminal: `git switch main`, then `git pull`, then `git switch -c 47-hire-date-window`.
   - git prints: `Switched to a new branch '47-hire-date-window'`
   - The three uncommitted files (`sql/practice/_template.sql`, `.claude/launch.json`, `CONTEXT.md`) come along. Don't stage them.

1. **Goal: the test file can see the two constants.**
   - **Task:** extend the existing `from … import` line so it brings in `AS_OF` and `EARLIEST_HIRE` too.
   - **Fill in:** `from hello_employee import ____, ____, build_employees`
   - **Clues:** which two constant names at the top of `generator/hello_employee.py` hold the window's end and start? Capitals sort before lowercase (`ruff check --fix` sorts them if not).
   - **Where it goes:** File `tests/test_generator.py` (tab says `test_generator.py`). Spot: the line `from hello_employee import build_employees`. Action: replace that whole line. The line above that stays: `from datetime import date` (then a blank line). Indent 0.
     ```text
     before:                                       after:
     from datetime import date                     from datetime import date

     from hello_employee import build_employees    from hello_employee import ____, ____, build_employees
     ```
   - **Check:** `python -m pytest tests/test_generator.py` → `4 passed`.
   <details><summary>Checkpoint</summary>

   `from hello_employee import AS_OF, EARLIEST_HIRE, build_employees`
   </details>

2. **Goal: every employee inside the window.**
   - **Task:** a new pytest function that builds 25 employees, checks the count, then loops with a chained comparison.
   - **Fill in:**
     ```python
     def test_hire_dates_inside_as_of_window():
         employees = build_employees(25)
         assert len(employees) == ____
         for e in employees:
             assert ____ <= e[____] <= ____
     ```
   - **Clues:** how many did you ask for? Which constant is the earliest a hire can be, which the latest? Which dict key holds when the person started (quotes: it's a key)? The constants get no quotes: they're names.
   - **Where it goes:** File `tests/test_generator.py`. Spot: after the last line of the file, `    assert first["hire_date"] == date(2019, 5, 4)`. Action: insert two blank lines, then the function. Indent 0 for `def`, 4 inside, 8 inside the loop.
   - **Check:** `python -m pytest tests/test_generator.py` → `5 passed`.
   <details><summary>Checkpoint</summary>

   ```python
   assert len(employees) == 25
   for e in employees:
       assert EARLIEST_HIRE <= e["hire_date"] <= AS_OF
   ```
   </details>

3. **Goal: see it fail on a bug in the code.** Checked by the tutor Dec 3: in `generator/hello_employee.py`, change `fake.random_int(0, window_days)` to `fake.random_int(0, window_days + 3650)` (the window ends 10 years late). Predict first: which tests fail? Run, read the failure, then `git restore generator/hello_employee.py`.
   <details><summary>Checkpoint</summary>

   Two fail. The new test stops at employee 100004, hired 2031-05-30 (13 of 25 land after `AS_OF`; a loop's `assert` stops at the first bad row). The golden test fails too: employee 100001 moves to 2021-11-03, because the bigger range changes the draw.
   </details>

4. **Goal: ship.** `python -m pytest` and `ruff check` pass. Stage `tests/test_generator.py` by name, commit, `git push -u origin 47-hire-date-window`, open the PR with `Closes #47` as the first line of the body.

</details>

<details>
<summary>🔁 Review items due</summary>

Most of the Day 7 queue is due today. At standup: *apply a transform once* (3 misses, mini-ticket #49). Comes up in the build: constant name vs string literal (step 2), false pass (the count line), chained comparison. The rest wait for `/quiz`.

</details>

<details>
<summary>🔗 Resources</summary>

- [Python tutorial: modules (importing names)](https://docs.python.org/3/tutorial/modules.html): section 6.1, `from module import a, b`.
- [Python docs: comparisons](https://docs.python.org/3/reference/expressions.html#comparisons): chained comparisons.
- [GH-900 path](https://learn.microsoft.com/en-us/training/paths/github-foundations/): collaboration features.

</details>

<details>
<summary>✅ Done when</summary>

- [x] Test checks all 25 employees against `EARLIEST_HIRE` and `AS_OF`, imported, not retyped
- [x] Seen failing on a planted code bug (employee 100004 → 2031-05-30; golden → 2021-11-03)
- [x] pytest + ruff pass; PR #52 merged with `closes #47` (after two tries at the keyword), #47 closed
- [ ] `/review` in a new chat (skipped; raise at the sprint review)
- Also shipped: PR #51 (learning-log table fix so the hub shows Days 5–7; M0 ticked). `/quiz` 5/5

</details>

</details>

---

<details>
<summary><b>NEXT · Day 9 · Issue #14: make the generator a package (<code>python -m generator</code>)</b></summary>

> **Sprint review first** (due: two weeks from Nov 22). What shipped, skills matrix, one stretch ticket, docs cleanup (CLAUDE.md section 6). If it fills the session, #14 moves to Day 10 and #13 part 1 to Day 11. Warm-up if there's time: #36 (`Closes #N`, 5 misses). Coaching rule 2 half-fires: on #14, ask before telling and give hints only after a real try. Local `main` is stale: branch from `origin/main` (step 0 below) or pull `main` after committing.

<details>
<summary>🎯 Goal and why it matters</summary>

The manager's ask: *one command that builds every file, from anywhere in the repo.* Right now the generator is a script called `hello_employee.py`. After today it's a **package** you run with `python -m generator`, the way real data tools are run.

This is a **refactor**: the structure changes, the output doesn't. Proving "the output is identical" is a skill reviewers look for in every refactor PR, and your tests from #9 do half the proving for you.

</details>

<details>
<summary>🗓 Agenda</summary>

| Block | What |
|---|---|
| Standup + review | 1 due review question |
| Lesson | Module vs package; `__init__.py`, `__main__.py`, `python -m`; package imports |
| Build | Move code into `generator/employees.py`, add `__main__.py`, update imports and tests |
| Check + ship | Output identical, pytest, ruff, `/quiz`, PR with `Closes #14` |
| Cert study | GH-900: *Introduction to GitHub* (pull requests and code review) |

</details>

<details>
<summary>📚 Deep dive: modules, packages and <code>python -m</code></summary>

| Term | What it is | Power BI version |
|---|---|---|
| **module** | One `.py` file you can import (`job_catalog.py`) | One query |
| **package** | A folder of modules with an `__init__.py` in it (`generator/`) | A query group |
| **`__init__.py`** | Marks the folder as a package. Can be empty. | The group's folder icon |
| **`__main__.py`** | What runs when you type `python -m generator` | The query that loads to the model |
| **`python -m generator`** | "Run the package named `generator`" (`-m` = **module mode**) | Refresh the whole model, not one query |

**Why `-m` works from the repo root:** Python looks for `generator` in the folder you're standing in. So `cd` to the repo root once, and every command works the same way. That's why the manager's ask says "from anywhere *in the repo*": one standard place to stand.

**Package imports name the package.** Inside a package, imports start from the package name:

```text
before:  from job_catalog import JOBS
after:   from generator.job_catalog import JOBS
```

Like a fully qualified table name in SQL (`schema.table`): no guessing which `JOBS` you mean.

**Renaming a file in Git: `git mv`.** `git mv generator/hello_employee.py generator/employees.py` moves the file *and* stages the rename, so its history follows it. Like renaming a query instead of deleting it and building a new one.

**How to prove a refactor didn't change anything:** run the old version and the new version and compare the CSVs. A **hash** is a fingerprint of a file's exact bytes. Same hash = identical file, to the last comma.

```powershell
Get-FileHash data/raw/employees.csv
```

Run it before and after: the `Hash` value must match. Payroll version: the register total ties before and after a system change.

</details>

<details>
<summary>🛠 Do it yourself</summary>

0. From `main` after #47 is merged: `git switch -c 14-generator-package`. Check the golden test still passes after the rename: it guards the refactor too.
1. Record the fingerprint *before* changing anything: `python generator/hello_employee.py`, then `Get-FileHash data/raw/employees.csv`. Copy the hash into a note.
2. Rename the module: `git mv generator/hello_employee.py generator/employees.py`.
3. Create `generator/__init__.py` (empty is fine; a one-line docstring is nicer).
4. Create `generator/__main__.py` that imports `main` from `generator.employees` and calls it.
   <details><summary>Hint (nudge)</summary>

   Two lines: an import line, then a call. Same `from x import y` shape you already use for `JOBS`.
   </details>
   <details><summary>Hint (partial code)</summary>

   ```python
   from generator.employees import ____

   ____()
   ```
   </details>
5. In `employees.py`, change the catalog import to the package form.
   <details><summary>Checkpoint</summary>

   `from generator.job_catalog import JOBS`
   </details>
6. Run `python -m generator`, then `Get-FileHash data/raw/employees.csv`. Does the hash match step 1?
   <details><summary>If it doesn't match</summary>

   Something changed the random call order or the seed. Compare `head()` with yesterday's output to find the first row that differs.
   </details>
7. Update the test import to `from generator.employees import build_employees`. I'll update the pytest config (scaffolding). `python -m pytest` must still pass.
8. `ruff check`, then ship: PR body starts with `Closes #14`, and mentions the matching hash as the proof.

</details>

<details>
<summary>🔁 Review items due</summary>

Whatever `docs/REVIEW_QUEUE.md` shows as due that day, most-missed first. Likely: list vs dict lookup, `KeyError` vs `IndexError`, `range` stop, type hints.

</details>

<details>
<summary>🔗 Resources</summary>

- [Python tutorial: modules and packages](https://docs.python.org/3/tutorial/modules.html): sections 6.1 and 6.4.
- [Python docs: `__main__`](https://docs.python.org/3/library/__main__.html): `__main__.py` in packages.
- [GH-900 path](https://learn.microsoft.com/en-us/training/paths/github-foundations/): pull requests and code review.

</details>

<details>
<summary>✅ Done when</summary>

- [ ] `python -m generator` writes `data/raw/employees.csv`
- [ ] The CSV hash matches the pre-refactor hash
- [ ] Tests pass with the package import
- [ ] PR merged with `Closes #14`

</details>

</details>

---

<details>
<summary><b>NEXT +1 · Day 10 · Issue #13 part 1: an org catalog and a department for every employee</b></summary>

<details>
<summary>🎯 Goal and why it matters</summary>

The manager's ask: *every cost report is cut by department and cost center, and the fake employees don't belong to any department.* #13 is 1–2 sessions, so per adjustment rule 1 it's split: **part 1 (this day)** builds the org catalog and gives each employee a seeded `department_code`; **part 2** does the pandas `merge` and the before/after row-count check.

Org keys are the spine of every Total Rewards report: legal entity → business unit → department → cost center. Same hierarchy you filter by in Power BI.

</details>

<details>
<summary>🗓 Agenda</summary>

| Block | What |
|---|---|
| Standup + review | re-run yesterday's `Get-FileHash` (must match) · 1 due review question |
| Lesson | Org keys (LE → BU → dept → cost center); a catalog as a list of dicts (you built `JOBS` on Day 2) |
| Build | `generator/org_catalog.py` with `ORGS` → `make_employee` picks a department → test: every `department_code` exists in `ORGS` |
| Check | pytest, ruff, `/quiz` |
| Ship | PR (part 1, no `Closes`: the issue stays open for part 2. Write `Part of #13`) |
| Cert study | GH-900: *Collaboration features* (issues) |

</details>

<details>
<summary>📚 Deep dive: org keys and why the call order matters</summary>

**The hierarchy.** One row per department, carrying its parents:

```text
legal_entity  business_unit  department_code  department_name   cost_center
LE01          BU100          D1001-FIN        Finance           CC1001
LE01          BU100          D1002-HR         Human Resources   CC1002
LE01          BU200          D2001-OPS        Operations        CC2001
```

This is a **flattened dimension**: every row repeats its parents, like a Power BI `dim_department` table with LE and BU columns so a slicer can filter at any level.

**A catalog is a list of dicts.** `ORGS` has the same shape as `JOBS`: each dict is one row, the keys are the column names.

**Warning: a new random call shifts every value after it.** The seed hands out random numbers in a fixed order. If `make_employee` picks a department *before* the name, every name, hire date and salary changes, and yesterday's golden test fails. Put the new pick **last** so earlier values don't move. (Predict at build time: what would the golden test say if the pick went first?)

</details>

<details>
<summary>🛠 Do it yourself</summary>

0. From `main` after #14 merged: `git switch -c 13-org-catalog`.
1. Create `generator/org_catalog.py` with a docstring and `ORGS = [ ... ]`: 2 business units, 5 departments, the five keys above. (Scaffolding-style; copy the shape of `JOBS`.)
2. In `make_employee`, after the salary line, pick one org row with the same seeded tool you used for `job_row`.
   <details><summary>Hint (nudge)</summary>

   Which `fake.` method picked a job from `JOBS`?
   </details>
   <details><summary>Hint (partial code)</summary>

   ```python
   org_row = fake.____(ORGS)
   ```
   </details>
3. Add `"department_code": org_row[____]` to the returned dict.
4. Run pytest: does the golden hire-date test still pass? (It should if the pick is last.)
5. Test: every employee's `department_code` is one of the codes in `ORGS` (build a `set` of valid codes, then assert each employee's code is `in` it).
6. Ship with `Part of #13` in the body.

</details>

<details>
<summary>🔗 Resources</summary>

- [Python tutorial: sets](https://docs.python.org/3/tutorial/datastructures.html#sets): membership with `in`.
- [Faker: `random_element`](https://faker.readthedocs.io/en/master/providers/baseprovider.html#faker.providers.BaseProvider.random_element)
- [GH-900 path](https://learn.microsoft.com/en-us/training/paths/github-foundations/): collaboration features.

</details>

<details>
<summary>✅ Done when</summary>

- [ ] `ORGS` has 2+ business units and 5+ departments
- [ ] Every employee has a `department_code` that exists in `ORGS` (tested)
- [ ] Golden hire-date test still passes (the pick went last)
- [ ] PR merged with `Part of #13`; #13 stays open for part 2 (merge + row counts)

</details>

</details>
