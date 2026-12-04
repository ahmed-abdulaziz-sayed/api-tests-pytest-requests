# API test framework (Python + pytest + requests)

> **Note:** this is a sample project I wrote to demonstrate test framework structure and practice. It runs against public demo APIs only ([restful-booker](https://restful-booker.herokuapp.com/apidoc/index.html) and [JSONPlaceholder](https://jsonplaceholder.typicode.com)). It is not employer work, not a production deliverable, and contains no proprietary code or data.

API tests with typed client classes, JSON-schema contract checks, positive and negative cases, fixtures that clean up after themselves, environment-based configuration, an HTML report with the HTTP exchange of every failed test, and CI with a lint gate.

## What it covers (62 tests)
| Area | Cases |
|---|---|
| Booking CRUD (restful-booker) | create, read back with schema check, full update, patch of three different fields, appears in list, delete then 404 |
| Booking extended | health check (`/ping`), auth returns a token, data-driven creation from `tests/data/booking_payloads.json` (three payloads, each read back field by field), creation without optional fields, filter by first name, filter with no matches, partial PUT rejected (400), patch of `additionalneeds`, second delete rejected (405), unknown route (404), JSON content type, response-time sanity |
| Booking negative | unknown id (404), incomplete payloads (data from `tests/data/invalid_bookings.json`), write and delete without token (403), three bad-credential logins |
| Posts contract (JSONPlaceholder) | schema checks for post, comment, user; list size; filter by user (three users); create, update, delete; missing ids (404); response-time sanity |
| Other resources | comment schema, comments of a post, album and photo schemas, photos of an album, todo schema, todos of a user, user with nested address and company, ten users, albums of a user, two filters combined, missing user and album (404), JSON content type on every resource, 404 body is an empty object |

Markers: `smoke`, `positive`, `negative`.

## Structure
```
config.py              typed settings from environment variables (.env supported)
.env.example           copy to .env; public demo credentials, none in the tests
clients/               BookerClient, PostsClient, recording hook (captures each HTTP exchange)
schemas.py             JSON schemas for the contract checks
conftest.py            fixtures (authenticated client, self-cleaning booking), failure dump hook
tests/                 test modules, tests/data/ holds test data
pyproject.toml         ruff settings
requirements*.txt      pinned runtime and dev dependencies
Makefile               install, test, smoke, lint, format
.github/workflows      CI: lint job, then test job, report uploaded
```

## Run it
Needs Python 3.10+.
```bash
python -m venv .venv && source .venv/bin/activate
make install
cp .env.example .env
make test       # everything
make smoke      # smoke subset
make lint
```

## Reporting and failure evidence
`reports/report.html` is a self-contained pytest-html report. For every failed test the request and response of each call (method, URL, body, status, time, response body) is added to the report and written to `reports/failures/`. CI uploads the `reports/` folder on every run.

## Design notes
- Clients wrap `requests` and return the response, so tests assert on status, headers and body themselves.
- The `booking` fixture creates a booking and deletes it afterwards, so tests leave no data behind.
- The demo services are shared public sandboxes, so an occasional slow response is possible; timeouts are configurable.
