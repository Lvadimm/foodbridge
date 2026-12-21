# Sprint 1 review and retrospective

**Held:** Monday 21 December 2026 (one day late, see below)
**Sprint:** 1, planned for 14 to 20 December
**Present:** Vadim (Scrum Master). PO, quality lead and UX lead roles played by
AI agents (simulated).

## What was planned

FB-01 to FB-07: project setup, registration for both roles, role-based login,
layout, and creating and editing listings.

## What got done

| Story | Status | Notes |
|-------|--------|-------|
| FB-01 Project setup and CI | Done | Django skeleton, custom User model, GitHub Actions |
| FB-02 Donor registration | Done | Duplicate emails rejected |
| FB-03 Recipient registration | Done | Shares one form class with donors |
| FB-04 Role-based login | Done | Built in three steps: test user, real accounts, role guard |
| FB-05 Layout and navigation | Partly | Base layout and navbar exist; full UI pass still to do |
| FB-06 Create listing | Not started | Carried into Sprint 2 |
| FB-07 Edit or withdraw listing | Not started | Carried into Sprint 2 |

Velocity: 13 of 21 planned points.

## Review feedback

- *As PO (simulated):* login and registration meet the acceptance criteria. Ask
  for a "Register" choice page so charities don't sign up as donors by mistake.
  Already added in FB-03.
- *As quality lead (simulated):* 23 tests, all green. Login by email is case
  insensitive, which is the right call. Want a test that a donor can't open a
  recipient page once real pages exist.

## Retrospective

**Went well**
- Building login in stages meant there was something working early.
- CI from day one caught a lint error straight away.

**Didn't go well**
- Coding started late. Sprint 0 planning ran long and the stack wasn't confirmed
  until today, so Sprint 1 slipped.
- The sprint review itself is a day late.

**Actions for Sprint 2**
- Vadim: push work to GitHub as it's done, one PR per story, not in batches.
- Carry FB-06 and FB-07 into Sprint 2 and plan with half capacity for Christmas.
