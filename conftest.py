from __future__ import annotations

from pathlib import Path

import pytest

from clients.booker_client import BookerClient
from clients.posts_client import PostsClient
from clients.recording import EXCHANGES
from config import Settings, load_settings

FAILURE_DIR = Path("reports/failures")


@pytest.fixture(scope="session")
def settings() -> Settings:
    return load_settings()


@pytest.fixture(scope="session")
def posts(settings: Settings) -> PostsClient:
    return PostsClient(settings.posts_url, settings.timeout)


@pytest.fixture(scope="session")
def booker(settings: Settings) -> BookerClient:
    client = BookerClient(settings.booker_url, settings.timeout)
    response = client.authenticate(settings.booker_user, settings.booker_password)
    assert "token" in response.json(), "could not authenticate against the booking service"
    return client


@pytest.fixture
def booking_payload() -> dict:
    return {
        "firstname": "Sample",
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking(booker: BookerClient, booking_payload: dict):
    """Create a booking for a test and delete it afterwards."""
    response = booker.create_booking(booking_payload)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    yield booking_id, booking_payload
    booker.delete_booking(booking_id)


@pytest.fixture(autouse=True)
def _reset_exchanges():
    EXCHANGES.clear()
    yield


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """On failure, dump the HTTP exchanges of the test to reports/failures and into the HTML report."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or report.passed:
        return
    text = "\n\n".join(EXCHANGES) or "(no HTTP exchanges recorded)"
    FAILURE_DIR.mkdir(parents=True, exist_ok=True)
    name = item.nodeid.replace("/", "_").replace("::", "__").replace("[", "_").replace("]", "")
    (FAILURE_DIR / f"{name}.txt").write_text(text)
    try:
        from pytest_html import extras

        report.extras = getattr(report, "extras", []) + [extras.text(text, "HTTP exchanges")]
    except ImportError:
        pass
