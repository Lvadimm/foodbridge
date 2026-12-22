# Sprint 3 planning

**Held:** Tuesday 22 December 2026
**Sprint:** 3, pulled forward to start and finish on 22 December
**Present:** Vadim (Scrum Master). PO, quality lead and UX lead roles played by
AI agents (simulated).

## Why today

Sprint 2 closed early, and Vadim asked to finish Sprint 3 the same day so
January is free for the reports and demo practice. v1.0.0 stays on 31 December
as a final check.

## Sprint goal

The full flow from listing to collection, with dashboards, admin tools, a report
and a live demo site.

## Committed stories

| Story | Points | Area |
|-------|--------|------|
| FB-14 Expire listings past their deadline | 5 | Reservations |
| FB-15 Mark a reservation collected | 2 | Reservations |
| FB-16 Donor dashboard | 5 | Dashboards |
| FB-17 Recipient dashboard | 3 | Dashboards |
| FB-18 Admin: see users and listings, suspend accounts | 3 | Admin |
| FB-19 Donation report with filters and CSV | 5 | Admin |
| FB-20 Demo data | 2 | Setup |
| FB-23 Live demo site | 3 | Setup |

Total: 28 points. FB-21 and FB-22 stay out of scope.

## Discussion: where to host the demo (FB-23)

Vadim raised the live demo on 21 December. GitHub Pages was the first idea, but
it only serves static files and can't run Django. Options compared:

| Option | Verdict |
|--------|---------|
| GitHub Pages | Static only, can't run the app |
| Render (free) | Runs Django, deploys from GitHub on every push to `main` |
| PythonAnywhere (free) | Works, but updates are manual and free apps expire after a month |
| Heroku | No free plan |
| Vercel | Built for front ends, awkward fit for Django |
| Supabase | Database and login service only, can't run Django |

Vadim chose Render. He has signed up and connected it.

- *As PO (simulated):* a public link is safer than one laptop on demo day.
- *As quality lead (simulated):* the free plan sleeps after 15 minutes idle and
  wipes its database on restart. Reloading demo data on every start turns that
  into a feature: every demo starts clean.
- *As UX lead (simulated):* open the site a few minutes before presenting so the
  first page doesn't take a minute to load in front of the class.

## Risks

| Risk | Plan |
|------|------|
| Eight stories in one day | They are small and already broken into stages; merge one at a time, CI green each time |
| Free host sleeps or restarts | Warm it up before the demo; laptop fallback with `runserver` |
| Admin demo login is public | Demo data only, reset on every restart |
