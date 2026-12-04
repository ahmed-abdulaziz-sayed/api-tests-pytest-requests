import os

import pytest

from clients.booker_client import BookerClient

BOOKER_URL = os.getenv("BOOKER_URL", "https://restful-booker.herokuapp.com")
POSTS_URL = os.getenv("POSTS_URL", "https://jsonplaceholder.typicode.com")


@pytest.fixture(scope="session")
def posts_url():
    return POSTS_URL


@pytest.fixture(scope="session")
def booker():
    # Public demo credentials documented by restful-booker.
    client = BookerClient(BOOKER_URL)
    client.authenticate("admin", "password123")
    return client


@pytest.fixture
def booking(booker):
    """Create a booking for a test and delete it afterwards."""
    payload = {
        "firstname": "Sample",
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast",
    }
    response = booker.create_booking(payload)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    yield booking_id, payload
    booker.delete_booking(booking_id)
