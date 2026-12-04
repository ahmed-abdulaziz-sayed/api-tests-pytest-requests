# API test suite (Python + pytest + requests)

> **Note:** this is a sample project I wrote to demonstrate test framework structure and practice. It runs against a public demo target only. It is not employer work, not a production deliverable, and contains no proprietary code or data.

REST API tests against two public demo services: [restful-booker](https://restful-booker.herokuapp.com/apidoc/index.html) (CRUD with token auth) and [JSONPlaceholder](https://jsonplaceholder.typicode.com) (read, filter and schema checks).

## What it covers
- Booking CRUD: create, read, full update, partial update, delete and check it is gone
- Negative cases: unknown id (404), write without a token (403), bad credentials
- Contract checks with `jsonschema`: response shape for a post, list size, filtering by user, create returns 201, missing ids return 404 (parametrised)

## Structure
```
clients/      small API client wrapping a requests Session (booker_client.py)
tests/        test modules grouped by area
conftest.py   fixtures: authenticated client, a booking created and cleaned up per test
.github/      CI workflow
```

## Run it
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                    # writes report.html
pytest -k booking -v
```
Override targets with `BOOKER_URL` and `POSTS_URL` if you host your own copies.

## Design notes
- Tests create their own data through a fixture and delete it afterwards, so they can run in any order.
- The client keeps endpoints and headers in one place, tests only describe behaviour.
- Both services are shared public sandboxes, so an occasional slow response or reset is possible. Timeouts are set on every call.
- JSONPlaceholder fakes writes (nothing is stored), so tests only check the response, not persistence.
