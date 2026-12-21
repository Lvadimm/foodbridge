# Architecture

FoodBridge is a single Django project with server-rendered pages. We looked at a
separate React front end with a REST API, but for a five week MVP that doubles the
number of moving parts, and the brief only asks for a simple, usable interface.

## Components

```
            Browser (HTML pages + Bootstrap)
                         |
                  Django URL routing
                         |
  +-----------+-----------+--------------+------------+
  | accounts  | listings  | reservations | dashboards |
  +-----------+-----------+--------------+------------+
                         |
                  Django ORM / models
                         |
          SQLite (dev)  /  PostgreSQL (demo)
```

| App            | What it does                                                | Owner  |
|----------------|-------------------------------------------------------------|--------|
| `accounts`     | Custom user model with a role, sign-up, login, role checks   | Vadim  |
| `listings`     | Create, edit and withdraw listings, search and filters      | Vasile |
| `reservations` | Reserve, cancel, collect, expiry rules                      | Bogdan |
| `dashboards`   | Donor and recipient dashboards, admin reports               | Alin, Vadim (reports) |

Each app owns its models, views, templates and tests. Apps talk to each other
through models and small service functions, never by reaching into another app's
views.

## Users and roles

There are three roles, stored on the user record:

- **donor**: a business with surplus food (supermarket, bakery, restaurant)
- **recipient**: a charity or community organisation that collects food
- **admin**: FoodBridge staff, created with `createsuperuser`

Users log in with their email address. Every page that belongs to one role checks
the role on the server, so hiding a link is never the only protection.

## Data model (summary)

Full field list is in `data-model.md`.

- `User` extends Django's `AbstractUser` with `role`, `organisation_name`, `phone`
  and `postcode`. It is set as `AUTH_USER_MODEL` before the first migration.
- `Listing` belongs to a donor and has a status: available, reserved, collected or
  expired.
- `Reservation` links a listing to a recipient. A database constraint allows only
  one active reservation per listing.

## Testing

- Unit tests with `pytest` and `pytest-django`, next to the code in each app's
  `tests/` folder.
- Acceptance tests as Gherkin `.feature` files in `features/`, run by `pytest-bdd`.
- GitHub Actions runs `ruff` and the full test suite on every push and pull request.
