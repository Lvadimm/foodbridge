# FoodBridge

FoodBridge connects businesses that have surplus food with charities and community
groups that can collect it. Donors post what they have, recipients reserve it, and
the food gets collected before it goes to waste.

This is the team project for SWE6301 Agile Programming.

**Live demo:** https://foodbridge-6fdn.onrender.com (switched off except around
demos, so it may not load at other times). See [docs/deployment.md](docs/deployment.md).

## Team

| Name   | Scrum role       | Area                                |
|--------|------------------|-------------------------------------|
| Vadim  | Scrum Master     | Project setup, CI, accounts, admin  |
| Vasile | Product Owner    | Listings, search and filters        |
| Bogdan | Quality lead     | Reservations, expiry, collection    |
| Alin   | UX and demo lead | Layout, dashboards, status badges   |

Vasile, Bogdan and Alin's roles are played by AI agents in sprint ceremonies,
agreed with the tutor. All code is committed by Vadim; each pull request says
which area and role it was built for. See [docs/sprints](docs/sprints/README.md).

## Running it locally

You need Python 3.12 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000. The admin site is at `/admin/`.

### Database

The app uses a local SQLite file (`db.sqlite3`) unless `DATABASE_URL` is set.
To use Postgres instead, point it at your database before running migrate:

```bash
export DATABASE_URL=postgres://user:password@localhost:5432/foodbridge
python manage.py migrate
```

### Demo data

```bash
python manage.py load_demo_data
```

This adds three donors, three charities and eleven listings, some already
reserved or collected. Every demo account uses the password `foodbridge-demo`,
with logins named after the team: `vasile@demo.test` (donor, Kirkstall Bakery),
`bogdan@demo.test` and `alin@demo.test` (charities) and `vadim@demo.test` (admin).

Listings expire when their deadline passes. Dashboards catch up on load, or run
`python manage.py expire_listings` (for example from a daily cron job).

## Tests and lint

```bash
pytest            # unit and acceptance tests
pytest --cov      # same, with a coverage report
pytest features   # only the Given/When/Then scenarios
ruff check .      # lint
```

CI runs the same commands on every push and pull request.

## How we work

Branches, commit messages and the Definition of Done are in
[CONTRIBUTING.md](CONTRIBUTING.md). The architecture is described in
[docs/architecture.md](docs/architecture.md). The burnup chart and risk board are
in [docs/evidence](docs/evidence/README.md).
