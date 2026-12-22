# UI feedback after the first live demo

**Date:** Tuesday 22 December 2026
**From:** Vadim, after opening the live demo on Render for the first time

## Feedback

> "There is nothing to talk about UI part. There is literally an empty page with
> no interface."

Checked the same evening by running the app with production settings (DEBUG off,
collected static files, demo data):

- Styling was loading fine and logging in worked for donor, charity and admin.
- The problem was the design itself. The logged-out home page was one heading
  and one sentence, and the other pages were plain Bootstrap lists with nothing
  to point at in a presentation.

## What we did

New story **FB-24 UI refresh** (branch `feature/FB-24-ui-refresh`), pulled into
Sprint 3 because the demo is 20% of the mark:

- Own theme on top of Bootstrap: colours, fonts, icons, navbar with the active
  page and the logged-in organisation, footer.
- Landing page with live numbers from the database, how it works in three steps
  and the next listings to go.
- Listings as cards with a category icon and a countdown that turns orange under
  six hours.
- Stat tiles on all three dashboards, a one-click Collected button for donors,
  pickup cards for charities, share bars on the admin report.
- Login and registration pages with a brand panel.

No behaviour changed apart from admins landing on the report after login.
Ten new tests cover the new template helpers and the home page numbers.

## Still open

- Checking every page on a real phone (the menu collapses, but nobody has
  used it on one yet).
- Getting someone outside the team to try it.
