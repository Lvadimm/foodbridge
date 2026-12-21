# FoodBridge

FoodBridge connects businesses that have surplus food with charities and community
groups that can collect it. Donors post what they have, recipients reserve it, and
the food gets collected before it goes to waste.

This is the team project for SWE6301 Agile Programming.

## Team

| Name   | Role                     | Area                                   |
|--------|--------------------------|----------------------------------------|
| Vadim  | Scrum Master, developer  | Project setup, CI, accounts, admin     |
| Vasile | Product Owner, developer | Listings, search and filters           |
| Bogdan | Quality lead, developer  | Reservations, expiry, collection       |
| Alin   | UX and demo lead         | Layout, dashboards, status badges      |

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

## Tests and lint

```bash
pytest            # unit and acceptance tests
pytest --cov      # same, with a coverage report
ruff check .      # lint
```

CI runs the same commands on every push and pull request.

## How we work

Branches, commit messages and the Definition of Done are in
[CONTRIBUTING.md](CONTRIBUTING.md). The architecture is described in
[docs/architecture.md](docs/architecture.md).
