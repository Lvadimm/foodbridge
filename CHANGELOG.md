# Changelog

All notable changes to FoodBridge, one entry per sprint release.

## Unreleased

### Added
- Acceptance tests as Given, When, Then scenarios in `features/`, written after
  the features
- Burnup chart from the git history and a risk board, in `docs/evidence/`

### Known gaps
- Donation report counts overdue listings as Available until a dashboard is opened
- Reserve form accepts a pickup time in the past
- Expired reservations stay in the charity's upcoming pickups

## v1.0.1 - 22 Dec 2026

### Changed
- Demo logins are named after the team: `vadim@demo.test` (admin),
  `vasile@demo.test` (donor), `bogdan@demo.test` and `alin@demo.test`
  (charities). Existing demo databases get the old logins renamed

### Checked
- The live site works on a phone (tried by Vadim on the live demo)

## v1.0.0 - 22 Dec 2026 (first full release)

Brought forward from 31 December so the team can rehearse the demo on the new
design.

### Added
- New interface: own theme, landing page with live numbers, listing cards with
  a countdown, redesigned dashboards, report and login pages
- Bootstrap, IBM Plex Sans and a few Heroicons served from the repo with their
  licences, so pages don't depend on any CDN
- Live demo link in the README (Render free plan, switched off between demos)
- UI feedback notes from three review rounds

### Changed
- Admins land on the donation report after logging in

### Known gaps
- Not yet checked on a real phone or by anyone outside the team
- Bugs found in January rehearsals go into v1.0.1

## v0.4.0 - 22 Dec 2026 (Sprint 3, feature complete)

### Added
- Listings past their collection deadline expire, on dashboard load or with `python manage.py expire_listings`
- Donors mark a reservation as collected and see who reserved their food
- Donor dashboard with totals, booked collections and history
- Recipient dashboard with upcoming collections sorted by deadline
- Admin can suspend and reactivate accounts; suspended users are told why they can't log in
- Donation report with date and category filters, totals and CSV export
- `python manage.py load_demo_data` with Leeds donors, charities and a demo admin
- Render blueprint for a free live demo site, friendly 404 page
- Sprint 3 planning, review and retro notes

### Fixed
- Expiring a listing during a failed reservation was rolled back with it

### Known gaps
- No exploratory testing or phone testing yet (planned for January)

## v0.3.0 - 22 Dec 2026 (Sprint 2)

### Added
- Donors can create, edit and withdraw listings (only while nobody has reserved them)
- Available food page with keyword and postcode search, category and date filters
- Recipients can reserve food with a pickup time and cancel their reservation
- Only one active reservation per listing: status check, row lock and a database constraint
- Coloured status badges on listings and reservations
- Re-plan, Sprint 2 review and retro, Sprint 3 planning notes

### Fixed
- Listings with a collection deadline in the past are now rejected
- Two charities could reserve the same listing in the first version of reservations

### Known gaps
- Listings don't expire on their own yet, and there are no dashboards (Sprint 3)

## v0.2.0 - 21 Dec 2026 (Sprint 1)

### Added
- Registration for food donors and recipient organisations
- Login by email against real accounts, logout as a POST
- `role_required` decorator and a 403 page, so each role only sees its own pages
- Sprint records: decision log, Sprint 1 review and retro, Sprint 2 planning

### Changed
- Login first shipped against a temporary test user, then moved to the database

### Known gaps
- Listings (FB-06, FB-07) slipped from Sprint 1 and carry into Sprint 2

## v0.1.0 - 21 Dec 2026 (Sprint 0)

### Added
- Architecture overview and contributing guide with the Definition of Done
- Django project skeleton with a base layout and home page
- Custom `User` model with donor, recipient and admin roles
- CI on GitHub Actions: lint, migration check and tests

### Known gaps
- No features yet. Registration and login come in Sprint 1.
