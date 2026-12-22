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

- ~~Checking every page on a real phone.~~ Done 22 Dec: Vadim used the live
  site on his phone and it works.
- Getting someone outside the team to try it.

## Second round, same evening

Vadim on the first redesign:

> "Overall yes, just a bit of AI unslop would be nice. For example coloured text
> in the boxes, or coloured boxes and icons. Icons should be clean without
> outline. And fonts something that are free to use."

Changes:

- White panels and normal text colour everywhere. No tinted boxes, no coloured
  headings or labels.
- Green is kept for buttons, links and the active menu item. Orange only marks a
  deadline under six hours, and status badges keep their colours because they
  carry meaning.
- Solid (filled) Bootstrap Icons with no tile or circle behind them.
- One font, IBM Plex Sans (SIL Open Font License). Font, icons and Bootstrap are
  now served from `static/vendor/` with their licence files, so the site doesn't
  rely on any CDN.

## Third round

Vadim: "Icons as well needs adjustments. Clean icons not emoji."

The food category icons (basket, flame, droplet, apple) read like emoji. Changes:

- Category icons removed. The category is shown as text, which says more anyway.
- Brand icon removed from the navbar; the name stands on its own.
- Bootstrap Icons replaced by six Heroicons from the 20px solid set (MIT): map
  pin, clock, calendar, arrows and a close mark. They're inlined as SVG through
  a small `{% icon %}` template tag, so they pick up the text colour.
- Checked templates, demo data and docs for emoji characters: none.
