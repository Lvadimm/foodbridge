# Changelog

All notable changes to FoodBridge, one entry per sprint release.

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
