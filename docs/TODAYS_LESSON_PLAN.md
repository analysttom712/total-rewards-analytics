# Today's Lesson Plan

Today plus the next **2 sessions**, always planned ahead. Each day has the goal, the agenda, an in-depth **deep dive**, a **do-it-yourself** path with hidden checkpoint answers, the review items due, resources, and "done when".

**How to use it:** open with **Ctrl+Shift+V** and click a day. If I'm not around, follow the *Do it yourself* section step by step: try each checkpoint before opening its answer. `/standup` rolls this forward every session; `/wrap` marks what got done.

---


<details>
<summary><b>📍 TODAY · Tue Dec 1 · Day 7 · Issue #19 (finish): same hire date on Windows and Linux</b></summary>

> **Resuming Day 6.** The code is on `19-as-of-date` and PR #46 is open with `Closes #19`. It passes on Windows; **CI on Linux fails** the golden test (Linux draws 2019-01-25, Windows 2020-08-18). Today: read the failure, gather evidence on Linux, fix, get CI green, `/review` in a new chat, merge.

<details>
<summary>🎯 Goal and why it matters</summary>

The ticket's promise is "same answer anywhere". Right now Windows and Linux give employee 100001 different hire dates from the same seed and the same code. CI is the second machine that caught it.

On the job: a recon that ties on your laptop but not on the reviewer's is not done. The fix is never "re-run until it passes". You find *why* the two disagree.

Tutor's pre-check (Dec 1): on Windows, employee 100001 is `Angel Hill · 2020-08-18 · job 1 · salary 104572`, stable across time zones and hash seeds. Faker's date math reads as platform-independent. So the cause isn't known yet. Today you collect the evidence that names it.

</details>

<details>
<summary>🗓 Agenda</summary>

| Block | What |
|---|---|
| Standup + review | the map · re-check the CSV hash · 1 due review question |
| Lesson | systematic debugging: reproduce → gather evidence where it fails → one hypothesis at a time |
| Build | read the CI log → temporary `print` in the test → push → read Linux's captured output → fix → remove the print |
| Check | CI green on #46 · `python -m pytest` · `ruff check` · `/quiz` |
| Ship | one PR-body line on the Linux cause → `/review` in a new chat → merge → #19 closes |
| Cert study | GH-900: *Introduction to GitHub* (GitHub Actions basics) |

</details>

<details>
<summary>📚 Deep dive: debugging something that only fails on another machine</summary>

**CI runner.** The GitHub Actions job runs on a fresh Linux virtual machine (`runs-on: ubuntu-latest` in `.github/workflows/checks.yml`), installs `requirements.txt` and runs `python -m pytest`. Job analogy: a second reviewer re-footing your recon on their own computer from the source files only.

**Systematic debugging.** Four moves, in order:
1. **Reproduce:** see the failure yourself (the CI log).
2. **Gather evidence where it fails:** you can't run code on the CI machine by hand, so you make the test *report* what it saw.
3. **One hypothesis at a time:** each piece of evidence rules something in or out.
4. **Fix the cause, not the symptom.** Changing the golden date to 2019-01-25 would make Linux pass and Windows fail: that's the symptom.

**Two hypotheses, and the evidence that splits them:**

```text
Windows, employee 100001:  name=Angel Hill  job_code=1  salary=104572  hire_date=2020-08-18
Linux,   employee 100001:  name=?           job_code=?  salary=?       hire_date=2019-01-25

A. name and job match, only the date differs  → the date step itself behaves differently on Linux
B. name or job differs too                    → the random stream differs before the date is drawn
```

**pytest's captured output.** pytest hides anything `print`ed during a test, and shows it only when that test **fails**, under a heading `Captured stdout call`. The golden test fails on Linux, so a `print(first)` inside it will show up in the CI log. Report analogy: a hidden detail table that only appears when a check goes red.

**"Works on my machine."** The classic phrase for this bug. It's why teams run CI on a clean machine at all.

</details>

<details>
<summary>🛠 Do it yourself</summary>

Windows: **terminal** = the VS Code terminal at the repo root. **Editor** = the file named in the step. Check `(.venv)` is at the start of the prompt (if not: `.venv\Scripts\Activate.ps1`). Ctrl+S before every terminal command.

0. **Goal: get back on the ticket's branch.** Terminal: `git switch 19-as-of-date`, then `git pull`.
   - git prints: `Switched to branch '19-as-of-date'` and then `Already up to date.`
   - `git log --oneline -1` shows `ebb399b Pin hire dates…`. The three uncommitted files (`sql/practice/_template.sql`, `.claude/launch.json`, `CONTEXT.md`) come along in the folder. Don't stage them.

1. **Goal: the "later day" check promised in the PR.** Terminal: `python generator/hello_employee.py`, then `Get-FileHash data/raw/employees.csv`. Predict first: same hash as Nov 28 (`D39A00DE…8347`)?
   <details><summary>Checkpoint</summary>

   It matches. Three days later, same file on Windows: the window no longer slides.
   </details>

2. **Goal: read the CI failure yourself.** GitHub (browser): PR #46 → **Checks** tab → **checks** → expand the **Tests** step. Scroll to the red `FAILED` line. Write down: the test name, the `>` line, the `E` line, and which date came from the code (left) vs the golden value (right).
   <details><summary>Checkpoint</summary>

   `test_first_hire_date_is_pinned` · `> assert first["hire_date"] == date(2020, 8, 18)` · `E assert datetime.date(2019, 1, 25) == datetime.date(2020, 8, 18)`. Left = what Linux's code produced; right = the golden value typed in by hand.
   </details>

3. **Goal: make the test report the whole employee on Linux.**
   - **Task:** using Python's built-in `print`, show the employee dict before the check runs.
   - **Fill in:**
     ```python
     print(____)
     ```
   - **Clues:** which variable holds the whole employee dict for 100001 (look at the line above the `assert`)?
   - **Where it goes:**
     1. File: `tests/test_generator.py` (tab says `test_generator.py`).
     2. Spot: between `first = build_employees(1)[0]` and `assert first["hire_date"] == date(2020, 8, 18)`.
     3. Action: insert.
     4. Indent: 4.
     5. Before → after:
        ```text
        before:                                         after:
        first = build_employees(1)[0]                   first = build_employees(1)[0]
        assert first["hire_date"] == date(2020, 8, 18)  print(____)
                                                        assert first["hire_date"] == date(2020, 8, 18)
        ```
   - **Check:** terminal `python -m pytest tests/test_generator.py` → `4 passed`, and **no** dict on screen (passing tests hide their prints).

4. **Goal: run it on Linux.** Terminal: stage `tests/test_generator.py` by name, commit with the message `Temporary: print employee 100001 to compare Linux and Windows`, then `git push`. Predict first: A or B (deep dive)?
   - GitHub: PR #46 → Checks → Tests → find `Captured stdout call` under the failure. Copy that one dict line into the chat.

5. **Goal: name the cause from the evidence.** Compare the Linux dict with Windows (`Angel Hill · job 1 · 104572 · 2020-08-18`). A or B? The fix comes from that answer; we work it out together.

6. **Goal: clean up and ship.** Delete the `print` line, apply the fix, `python -m pytest`, `ruff check`, commit, push. CI green. Add one line to the PR body saying what the Linux difference was. `/review` in a new chat, then merge.

</details>

<details>
<summary>🔁 Review items due</summary>

From `docs/REVIEW_QUEUE.md`, three days off so most of the queue is due. Asked at standup: *apply a transform once* (½ last time, 2 misses). Comes up in the build: constant name vs string literal, false pass ("a perfect result: what did it check?"). The rest wait for `/quiz`.

</details>

<details>
<summary>🔗 Resources</summary>

- [pytest: how to capture stdout/stderr output](https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html): why prints only appear for failing tests.
- [pytest: how to write and report assertions](https://docs.pytest.org/en/stable/how-to/assert.html): reading the `>` and `E` lines.
- [GH-900 path](https://learn.microsoft.com/en-us/training/paths/github-foundations/): *Introduction to GitHub*.

</details>

<details>
<summary>✅ Done when</summary>

- [x] CSV hash on Windows still `D39A00DE…8347` (Dec 2, before the fix; after the fix it's `0C57ABA5…BBAA`)
- [x] CI failure read and written down by Thomas
- [x] Linux's employee 100001 captured; cause named: A (hire date first to differ), Faker's `randint` (Windows) vs `uniform` (Linux)
- [x] Debug `print` removed; CI green on #46 (`a577278`)
- [x] PR body says what the Linux difference was
- [ ] `/review` in a new chat; merged; #19 closed (carried to Day 8's standup)

</details>

</details>

---

<details>
<summary><b>NEXT · Day 8 · Issue #47: every hire date falls inside the as-of window</b></summary>

> **First, close out #19:** if PR #46 isn't merged yet, run `/review 46` in a new chat, act on the findings, merge, and check that #19 closed. Optional 15-minute warm-up: #49 (apply a transform once).

<details>
<summary>🎯 Goal and why it matters</summary>

The manager's ask: *nobody in a file run as of Nov 1 can show a hire date after Nov 1, or before the company's records begin.* #19 pinned the window; nothing yet tests that every employee lands inside it. This is a **range rule** over a whole table: the same idea as dbt's `accepted_range` test in Phase 3, and the recon check "no transaction dated after period end".

Small ticket (0.5 session). It reuses three things you already have: the constants, the chained comparison from test 3, and the "how many did it check?" guard against a false pass.

</details>

<details>
<summary>🗓 Agenda</summary>

| Block | What |
|---|---|
| Standup + review | 1 due review question |
| Lesson | importing constants from a module (one source of truth) · a range rule over every row |
| Build | test that loops all 25 employees → count check → break it on purpose |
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

One `import` line can bring in several names, separated by commas.

**A range rule over every row.** Test 3 already does this for salaries: `job["salary_min"] <= e["salary"] <= job["salary_max"]`. Same shape, different columns. SQL version: `where hire_date not between :earliest and :as_of` should return 0 rows.

**Guard against a false pass.** A loop over an empty list runs 0 times and "passes". Counting what you checked (`len(employees) == 25`) proves the rule saw everyone.

</details>

<details>
<summary>🛠 Do it yourself</summary>

0. From `main` after #19 merged: `git switch main`, `git pull`, `git switch -c 47-hire-date-window`.
1. **Goal: the test can see the two constants.** In `tests/test_generator.py`, change `from hello_employee import build_employees` so it also imports `AS_OF` and `EARLIEST_HIRE`.
   <details><summary>Hint (nudge)</summary>

   Same line, more names after `import`, separated by commas. Capitals sort before lowercase; `ruff check --fix` sorts them if you get the order wrong.
   </details>
2. **Goal: every employee inside the window.** New test `test_hire_dates_inside_as_of_window`: build 25, loop, chained comparison with the two constants.
   <details><summary>Hint (partial code)</summary>

   ```python
   def test_hire_dates_inside_as_of_window():
       employees = build_employees(25)
       assert len(employees) == ____
       for e in employees:
           assert ____ <= e[____] <= ____
   ```
   </details>
3. **Goal: see it fail on a bug in the code.** The tutor checks the planted bug really fails *before* handing it over (Day 5 and 6 lesson). Candidate (checked Dec 2 against the #19 fix, `a577278`): in `hello_employee.py`, `fake.random_int(0, window_days)` → `fake.random_int(0, window_days + 3650)` (window ends 10 years late; 13 of 25 hires land after `AS_OF`). The golden hire-date test fails too, since employee 100001 moves to 2021-11-03: say so before he runs it. **Also decide inclusive vs exclusive:** `random_int(0, window_days)` can return `window_days` itself, so a hire *on* `AS_OF` is possible. `<=` on both ends matches that (like `BETWEEN`). Predict first, run, read the failure, undo.
4. `python -m pytest` → 5 passed (generator file) · `ruff check` · PR body starts `Closes #47`.

</details>

<details>
<summary>🔁 Review items due</summary>

Whatever `docs/REVIEW_QUEUE.md` shows as due, most-missed first. Likely: false pass, chained comparison, `Closes #N`.

</details>

<details>
<summary>🔗 Resources</summary>

- [Python tutorial: modules (importing names)](https://docs.python.org/3/tutorial/modules.html): section 6.1, `from module import a, b`.
- [Python docs: comparisons](https://docs.python.org/3/reference/expressions.html#comparisons): chained comparisons.
- [GH-900 path](https://learn.microsoft.com/en-us/training/paths/github-foundations/): collaboration features.

</details>

<details>
<summary>✅ Done when</summary>

- [ ] Test checks all 25 employees against `EARLIEST_HIRE` and `AS_OF`, imported, not retyped
- [ ] Seen failing on a planted code bug
- [ ] pytest + ruff pass; PR merged with `Closes #47`

</details>

</details>

---

<details>
<summary><b>NEXT +1 · Day 9 · Issue #14: make the generator a package (<code>python -m generator</code>)</b></summary>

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
<summary><b>LATER · Issue #13 part 1: an org catalog and a department for every employee</b></summary>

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
