# Decision log

| Date        | Decision | Why | Decided by |
|-------------|----------|-----|------------|
| 21 Dec 2026 | Build in Python with Django 6.1, server-rendered templates and Bootstrap | Login, admin, ORM and test client come built in, which saves time on a five week MVP | Vadim |
| 21 Dec 2026 | Test with pytest and pytest-django, acceptance tests with pytest-bdd | One command runs everything, locally and in CI | Vadim |
| 21 Dec 2026 | Git flow: `main` for releases, `develop` for integration, one branch per story | Keeps each story reviewable on its own and shows how the work grew | Vadim |
| 21 Dec 2026 | Team roles for Vasile, Bogdan and Alin played by AI agents, clearly labelled | They can't attend because of distance; agreed with the tutor in class | Vadim, with tutor |
| 21 Dec 2026 | Users log in with email, not a username | Donors and charities know their email; one less thing to remember | Vadim |
| 21 Dec 2026 | Finish all features by 31 Dec instead of 10 Jan | Leaves two weeks in January for the individual reports, testing and demo practice | Vadim |
| 21 Dec 2026 | Host the live demo on Render's free plan, not GitHub Pages | Pages only serves static sites; Render runs Django for free | Vadim |
| 22 Dec 2026 | Render confirmed for the demo site | Compared with PythonAnywhere (manual updates, free apps expire after a month), Heroku (no free plan), Vercel (awkward fit for Django) and Supabase (database and login only, can't run Django) | Vadim |
| 22 Dec 2026 | Close Sprint 2 and run Sprint 3 the same day | Sprint 2 finished early; frees January for reports and demo practice | Vadim |
| 22 Dec 2026 | Stay on Render, with the demo service suspended between demos | Render's free plan needs a card on file and bandwidth over the free allowance is billed. PythonAnywhere (no card) was the alternative, but updates there are manual and the app must be renewed monthly. Suspending the service keeps the cost at zero in practice | Vadim |
| 22 Dec 2026 | Release v1.0.0 today instead of 31 December | The new design is approved and the demo site only updates from `main`; releasing now gives January for rehearsals. Fixes after this go out as v1.0.1 | Vadim |
