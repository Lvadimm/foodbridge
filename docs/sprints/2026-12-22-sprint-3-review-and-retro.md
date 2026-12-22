# Sprint 3 review and retrospective

**Held:** Tuesday 22 December 2026
**Sprint:** 3, planned and finished on 22 December (originally 4 to 10 January)
**Present:** Vadim (Scrum Master). PO, quality lead and UX lead roles played by
AI agents (simulated).

## What was planned

FB-14 to FB-20 and FB-23: expiry, collection, both dashboards, admin suspend,
the donation report, demo data and the live demo site. 28 points.

## What got done

| Story | Status | Notes |
|-------|--------|-------|
| FB-14 Expire listings | Done | Tests written first. Found and fixed a bug: the expiry was rolled back along with the failed reservation |
| FB-15 Mark collected | Done | Donor only, active reservation only, before the deadline |
| FB-16 Donor dashboard | Done | Plain list first, then totals, bookings and history |
| FB-17 Recipient dashboard | Done | Upcoming collections sorted by deadline; home page sends users to their dashboard |
| FB-18 Admin suspend | Done | Suspended users are told why they can't log in |
| FB-19 Donation report | Done | Raw table, then filters, then totals and CSV export |
| FB-20 Demo data | Done | Three Leeds donors, three charities, eleven listings |
| FB-23 Live demo site | Done in code | Render blueprint merged; the site goes live once `main` has it |

Velocity: 28 of 28 points. Both Sprint 2 and Sprint 3 closed on 22 December.

## Review feedback

- *As PO (simulated):* every Must and Should story from the backlog is in. The
  full journey works: a bakery lists bread, a food bank reserves it, the bakery
  marks it collected, and the admin report counts it.
- *As quality lead (simulated):* 93 tests, all green on every merge. The expiry
  rollback bug is a good example for the report of a test catching a real fault
  before it shipped.
- *As UX lead (simulated):* dashboards are clear. The phone check from the
  Sprint 2 review still hasn't happened, so it goes on the January list.

## Retrospective

**Went well**
- Small branches merged one at a time kept CI green all day.
- Staged versions (report: table, then filters, then totals) made each step easy
  to review.

**Didn't go well**
- Two sprints in one day leaves no room for exploratory testing or stakeholder
  feedback between them. Both move to January.
- No one outside the team has used the app yet.

**Actions for January**
- Exploratory testing session with two browsers open (reservation edge cases).
- Check every page on a phone.
- Run the demo on the live site at least twice before presenting.
- v1.0.0 on 31 December after a last check.
