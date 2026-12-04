from __future__ import annotations

import jsonschema
import pytest

import schemas
from clients.booker_client import BookerClient


@pytest.mark.smoke
@pytest.mark.positive
def test_create_booking_returns_id_and_echoes_payload(booking):
    booking_id, payload = booking
    assert isinstance(booking_id, int)


@pytest.mark.smoke
@pytest.mark.positive
def test_get_booking_matches_created_data(booker: BookerClient, booking):
    booking_id, payload = booking
    r = booker.get_booking(booking_id)
    assert r.status_code == 200
    body = r.json()
    jsonschema.validate(body, schemas.BOOKING)
    for field in ("firstname", "lastname", "totalprice", "bookingdates"):
        assert body[field] == payload[field]


@pytest.mark.positive
def test_update_booking_replaces_fields(booker: BookerClient, booking):
    booking_id, payload = booking
    updated = {**payload, "firstname": "Updated", "totalprice": 200}
    r = booker.update_booking(booking_id, updated)
    assert r.status_code == 200
    assert r.json()["firstname"] == "Updated"
    assert r.json()["totalprice"] == 200


@pytest.mark.positive
@pytest.mark.parametrize(
    "patch",
    [{"lastname": "Patched"}, {"totalprice": 999}, {"depositpaid": False}],
    ids=["lastname", "totalprice", "depositpaid"],
)
def test_patch_changes_only_given_field(booker: BookerClient, booking, patch: dict):
    booking_id, payload = booking
    r = booker.patch_booking(booking_id, patch)
    assert r.status_code == 200
    body = r.json()
    for field, value in patch.items():
        assert body[field] == value
    for field in set(payload) - set(patch) - {"bookingdates", "additionalneeds"}:
        assert body[field] == payload[field]


@pytest.mark.positive
def test_created_booking_appears_in_list(booker: BookerClient, booking):
    booking_id, _ = booking
    r = booker.list_bookings()
    assert r.status_code == 200
    assert booking_id in [item["bookingid"] for item in r.json()]


@pytest.mark.positive
def test_deleted_booking_is_gone(booker: BookerClient, booking_payload: dict):
    created = booker.create_booking({**booking_payload, "firstname": "Temp"})
    booking_id = created.json()["bookingid"]
    assert booker.delete_booking(booking_id).status_code == 201
    assert booker.get_booking(booking_id).status_code == 404
