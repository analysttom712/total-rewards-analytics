# Skills Matrix

0 = never seen · 1 = with heavy help · 2 = with hints · 3 = on my own · 4 = could teach it

| Skill | Rating | Last updated | Note |
|---|---|---|---|
| Git basics (commit, branch, push) | 2 | 2026-11-28 | Staged two files by name and left 8 others out; named `--amend` and its new commit ID unprompted; `push -u` ✓ in the quiz. Before that, 2026-11-26: Used `git restore` to undo a saved bad edit, amended a commit message, and predicted that plain `git push` works after `-u`. Mixed up an unsaved editor tab with a file on disk |
| GitHub flow (issues, PRs, review) | 2 | 2026-12-03 | Day 8: PR #52 opened and merged, but the closing line took three tries (`____ #47`, `PR #47`, `closes #47`); merged #46 and #52 without a fresh-chat review. Before that, 2026-11-26: Opened PR #35 with `gh pr create` and merged it; `Closes #9` closed the issue. Still writes the keyword wrong under quiz (`fixes issue #19`), mini-ticket #36 |
| Python basics | 2 | 2026-11-24 | Predicted list/dict lookups and their errors; wrote the append loop after a partial-code hint. `print` vs `return` and applying ×12 once still shaky |
| pandas | 2 | 2026-11-24 | Built a DataFrame → CSV (#3) with help; in review predicted `shape`, dtypes, the `to_datetime` result and a vectorized column on his own |
| pytest / ruff | 2 | 2026-12-03 | Day 8: wrote a range-rule test over every row with the constants imported, predicted which two tests a planted bug would fail, read `TypeError: unhashable` himself; the count line needed a bigger hint. Before that, 2026-11-28: Wrote a golden-value test with bigger hints, no partial code (fixed the `[1:25]` slice to `[0]` himself); read a `NameError` himself; predicted which planted bug fails the test. Skipped reading `I001` and `ValueError` |
| SQL joins & aggregation | 2 | 2026-11-25 | Predicted a left join + `where` returning 7 of 10 rows and moved the rule to `on` (quiz, not yet hands-on) |
| SQL CTEs & window functions | 1 | | |
| Effective-dated / as-of logic | 2 | 2026-12-03 | Day 8: explained why `<=` lets a hire on `AS_OF` pass and why an imported `AS_OF` avoids a false alarm when the date moves. Before that, 2026-11-28: Familiar from HR reporting. Pinned the generator to `AS_OF`, explained why a sliding window start moves every date, and spotted the next rule (no hires after `AS_OF`) |
| dbt models & layering | 0 | | |
| dbt tests, macros, snapshots | 0 | | |
| Power BI modeling & DAX | 2 | 2026-11-26 | In progress: studying on DataCamp alongside this project (PL-300 path). Analogies to Power Query/DAX get a one-line explanation, not assumed |
| Power BI RLS & deployment | 1 | | |
| GitHub Actions CI | 1 | 2026-12-02 | Read a failing CI job's Tests log himself (test name, `>` and `E` lines); used a temporary print to get evidence from the Linux runner; knows `runs-on` picks the OS |
| AWS IAM / S3 / Glue / Athena | 0 | | |
| PySpark | 0 | | |
| Fabric (lakehouse, KQL) | 0 | | Optional, Phase 7 |
| Troubleshooting / incident response | 2 | 2026-12-02 | Day 7: traced a Linux-only failure with guidance: read the CI failure and Git's overwrite error himself, named the first differing field, read the library's `if platform.system()` and explained it. Still needs the method laid out; mixes up names under pressure |
