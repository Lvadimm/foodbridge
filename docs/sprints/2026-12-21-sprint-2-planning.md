# Sprint 2 planning

**Held:** Monday 21 December 2026
**Sprint:** 2, 21 December 2026 to 3 January 2027 (two weeks, half pace over Christmas)
**Present:** Vadim (Scrum Master). PO, quality lead and UX lead roles played by
AI agents (simulated).

## Sprint goal

A charity can find food and reserve it, and nobody can double-book.

## Committed stories

| Story | Points | Area |
|-------|--------|------|
| FB-06 Create listing (carried over) | 5 | Listings |
| FB-07 Edit or withdraw listing (carried over) | 3 | Listings |
| FB-08 Search by keyword or area | 3 | Listings |
| FB-09 Filter by category and deadline | 3 | Listings |
| FB-10 Reserve a listing | 5 | Reservations |
| FB-11 Cancel a reservation | 3 | Reservations |
| FB-12 Block duplicate reservations | 3 | Reservations |
| FB-13 Status badges | 2 | UI |

Total: 27 points. That's more than Sprint 1's 13, so FB-09 and FB-13 are the
first to drop if the sprint runs short.

- *As PO (simulated):* FB-10 to FB-12 are the most important. If anything slips,
  protect those.
- *As quality lead (simulated):* write the reservation tests first, especially the
  double booking one, and keep red and green commits separate for the report.

## Risks

| Risk | Likelihood | Impact | Plan |
|------|------------|--------|------|
| Christmas cuts available hours | High | Medium | Half capacity planned, clear drop list |
| Listing model changes break reservations | Medium | High | Agree the Listing fields before reservations start |
| Late start from Sprint 1 | Already happened | Medium | Push smaller PRs more often |
