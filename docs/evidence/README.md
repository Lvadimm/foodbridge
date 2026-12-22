# Evidence for the report

Made on 22 December 2026, after the features were finished.

- `burnup.png`: burnup chart, drawn from the git history by `burnup.py`. The
  numbers are in `burnup.csv`.
- `risk-board.md` and `risk-board.png`: every risk in one place, with the date
  each one was first written down.

## Burnup: how to read it

Two lines, because they tell different stories. Most stories were written on
21 December and then merged one by one on 22 December. The merged line on its own
would look like steady coding through the second day, and it wasn't.

Points come from the backlog and the sprint planning notes. FB-05 counts as done
when the UI refresh (FB-24) finished it, because the Sprint 1 review marked it as
partly done. The optional stories FB-21 and FB-22 were dropped in the re-plan and
aren't in the scope line.

## Acceptance tests

The scenarios are in [`features/`](../../features), written as Given, When, Then
and run with `pytest features`. They were written on 22 December, after the
features they describe, so they check finished work and did not drive it. The
tests that did come first are the unit tests for FB-12 (double booking) and FB-14
(expiry), where the failing tests have their own commit before the fix.

| File | Stories | Scenarios |
|------|---------|-----------|
| `registration_and_login.feature` | FB-02, FB-03, FB-04 | 4 |
| `listings.feature` | FB-06, FB-07, FB-13 | 5 |
| `search.feature` | FB-08, FB-09 | 2 (one runs with four searches) |
| `reservations.feature` | FB-10, FB-11, FB-12, FB-14, FB-15 | 6 |
| `dashboards.feature` | FB-16, FB-17 | 2 |
| `admin.feature` | FB-18, FB-19 | 3 |

That is 22 scenarios, which run as 25 tests.
