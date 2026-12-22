# Sprint 2 review and retrospective

**Held:** Tuesday 22 December 2026
**Sprint:** 2, planned for 21 to 26 December (re-planned on 21 Dec), closed early on 22 Dec
**Present:** Vadim (Scrum Master). PO, quality lead and UX lead roles played by
AI agents (simulated).

## What was planned

FB-06 to FB-13: create and edit listings, search, filters, reserve, cancel,
blocking double bookings and status badges. 27 points.

## What got done

| Story | Status | Notes |
|-------|--------|-------|
| FB-06 Create listing | Done | Past deadlines rejected (added after the first version accepted them) |
| FB-07 Edit or withdraw listing | Done | Only the owner, only while available |
| FB-08 Search | Done | Keyword on title and description, postcode area from the start |
| FB-09 Filters | Done | Category and collection date, combine with search |
| FB-10 Reserve | Done | First version allowed two people to reserve the same food |
| FB-11 Cancel | Done | Listing goes back to available |
| FB-12 Block double booking | Done | Written test first: failing tests committed, then the fix |
| FB-13 Status badges | Done | One template tag, used on every list |

Velocity: 27 of 27 points. Sprint 2 closed four days earlier than the re-plan
because the stories were small and nothing was blocked.

## Review feedback

- *As PO (simulated):* the core flow works end to end: a charity can find food,
  reserve it and cancel. Search by postcode area is enough for the demo.
- *As quality lead (simulated):* the double booking fix has three layers (status
  check, row lock, unique constraint) and a test for each. 60 tests, all green.
  The stale-copy test is the most convincing one for the report.
- *As UX lead (simulated):* badges make the status obvious at a glance. Check
  every page on a phone screen during hardening, since nobody has yet.

## Retrospective

**Went well**
- Staged versions paid off: FB-10 shipped first with a known gap, FB-12 closed it.
- Merging one story at a time with CI green each time kept `develop` stable.

**Didn't go well**
- Sprint 2 was squeezed into far less time than planned, so there was no
  exploratory testing during the sprint.

**Actions for Sprint 3**
- Start Sprint 3 straight away (decided today, see the planning notes).
- Keep one merge per story and keep CI green.
- Exploratory testing moves to January, before the demo.
