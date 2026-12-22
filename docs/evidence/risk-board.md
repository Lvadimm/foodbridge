# Risk board

**Put together:** Tuesday 22 December 2026, evening, after v1.0.1.

There was no single board during the sprints. Risks were written down in the
planning and review notes as they came up, and this page gathers them in one
place. "First recorded" says where and when each one was written down. Risks
marked **new** were added today, with today's scores.

Columns follow ROAM: resolved, owned, accepted, mitigated. Likelihood and impact
are scored low, medium or high. Scores marked * were given today, because the
original note didn't have any. For resolved risks they describe the risk before
it was closed.

## Owned: still needs work

| ID | Risk | Likelihood | Impact | First recorded | Next step | Owner |
|----|------|------------|--------|----------------|-----------|-------|
| R1 | No exploratory testing yet, so faults outside the scripted tests stay hidden | High* | High* | 21 Dec, re-plan | Team session with two browsers in early January, notes kept as it happens | Whole team |
| R2 | Nobody outside the team has used the app | High* | Medium* | 22 Dec, Sprint 3 review | Get one person from outside to try it before the demo | Vadim |
| R3 | Almost all the work landed on 21 and 22 December, so the history doesn't show steady progress | High | High | 22 Dec, **new** | Say so in the report, use real dates only, log January work as it happens | Vadim |
| R4 | The tutor's agreement to simulated team roles was given in class, not in writing | Medium | High | 22 Dec, **new** | Ask the tutor to confirm by email before the reports are written | Vadim |
| R5 | Three faults found while writing the acceptance tests: overdue food in the report, past pickup times, expired pickups | High | Medium | 22 Dec, **new** | Fix and test each one before the demo | Vadim |

## Mitigated: less likely or less harmful now

| ID | Risk | Likelihood | Impact | First recorded | What was done | Owner |
|----|------|------------|--------|----------------|---------------|-------|
| R6 | Free hosting sleeps when idle and wipes its database on restart | High* | Medium* | 21 Dec, re-plan | Demo data reloads on every start; open the site early; laptop as backup | Vadim |
| R7 | Render bills for bandwidth over the free allowance | Low* | Medium* | 22 Dec, decision log | Site suspended between demos | Vadim |

## Accepted: known, and we live with it

| ID | Risk | Likelihood | Impact | First recorded | Why | Owner |
|----|------|------------|--------|----------------|-----|-------|
| R8 | The demo admin login is public | Medium* | Low* | 22 Dec, Sprint 3 planning | Demo data only, and it resets on every restart | Vadim |

## Resolved: closed

| ID | Risk | Likelihood | Impact | First recorded | How it closed |
|----|------|------------|--------|----------------|---------------|
| R9 | Christmas cuts the hours available | High | Medium | 21 Dec, Sprint 2 planning | All planned stories merged by 22 Dec |
| R10 | Changes to the listing model break reservations | Medium | High | 21 Dec, Sprint 2 planning | The model needed no database changes after FB-06 |
| R11 | Late start carried over from Sprint 1 | Happened | Medium | 21 Dec, Sprint 2 planning | FB-06 and FB-07 finished in Sprint 2 |
| R12 | Eight stories merged in one day | Medium* | High* | 22 Dec, Sprint 3 planning | Merged one at a time, tests green each time |
| R13 | Two charities can reserve the same food (first version of FB-10) | High* | High* | 22 Dec, Sprint 2 review | FB-12: status check, row lock and database constraint |
| R14 | Pages never checked on a phone | Medium* | Medium* | 22 Dec, Sprint 2 review | Vadim used the live site on a phone on 22 Dec |

## The three faults behind R5

1. The donation report doesn't expire overdue listings first, so food past its
   deadline is counted as Available until somebody opens a dashboard.
2. The reserve form accepts a pickup time in the past.
3. A reserved listing that expires stays in the charity's upcoming pickups, with
   an Expired badge.
