"""More restful-booker cases: health, auth, data-driven creation, filters and update rules."""

from __future__ import annotations

import json
from pathlib import Path

import jsonschema
import pytest

import schemas
from clients.booker_client import BookerClient

PAYLOADS = json.loads((Path(__file__).parent / "data" / "booking_payloads.json").read_text())


@pytest.mark.smoke
@pytest.mark.positive
def test_ping_reports_the_service_is_up(booker: BookerClient):
    assert booker.ping().status_code == 201


@pytest.mark.positive
def test_auth_returns_a_token(booker: BookerClient, settings):
    r = booker.authenticate(settings.booker_user, settings.booker_password)
    assert r.status_code == 200
    body = r.json()
    assert isinstance(body["token"], str) and len(body["token"]) > 5
    assert set(body) <= {"token", "reason"}


@pytest.mark.positive
@pytest.mark.parametrize("case", PAYLOADS, ids=[c["id"] for c in PAYLOADS])
def test_created_booking_reads_back_every_field(booker: BookerClient, case: dict):
    """Data-driven creation: each payload is created, read back field by field, then deleted."""
    payload = case["payload"]
    created = booker.create_booking(payload)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]
    try:
        body = booker.get_booking(booking_id).json()
        jsonschema.validate(body, schemas.BOOKING)
        for field in ("firstname", "lastname", "totalprice", "depositpaid", "bookingdates"):
            assert body[field] == payload[field]
        assert body.get("additionalneeds") == payload.get("additionalneeds")
    finally:
        booker.delete_booking(booking_id)


@pytest.mark.positive
def test_create_without_additional_needs_is_accepted(booker: BookerClient, booking_payload: dict):
    payload = {k: v for k, v in booking_payload.items() if k != "additionalneeds"}
    created = booker.create_booking(payload)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]
    try:
        assert "additionalneeds" not in booker.get_booking(booking_id).json()
    finally:
        booker.delete_booking(booking_id)


@pytest.mark.positive
def test_filter_by_first_name_returns_the_booking(booker: BookerClient, booking_payload: dict):
    payload = {**booking_payload, "firstname": "FilterCase"}
    created = booker.create_booking(payload)
    booking_id = created.json()["bookingid"]
    try:
        r = booker.list_bookings(firstname="FilterCase")
        assert r.status_code == 200
        assert booking_id in [item["bookingid"] for item in r.json()]
    finally:
        booker.delete_booking(booking_id)


@pytest.mark.positive
def test_filter_by_unknown_name_returns_nothing(booker: BookerClient):
    r = booker.list_bookings(firstname="NoSuchGuestAnywhere")
    assert r.status_code == 200
    assert r.json() == []


@pytest.mark.negative
def test_partial_put_is_rejected(booker: BookerClient, booking):
    """PUT replaces the whole booking, so a body with one field is a bad request."""
    booking_id, _ = booking
    assert booker.update_booking(booking_id, {"firstname": "Partial"}).status_code == 400


@pytest.mark.positive
def test_patch_can_add_additional_needs(booker: BookerClient, booking):
    booking_id, _ = booking
    r = booker.patch_booking(booking_id, {"additionalneeds": "Late checkout"})
    assert r.status_code == 200
    assert r.json()["additionalneeds"] == "Late checkout"
    assert booker.get_booking(booking_id).json()["additionalneeds"] == "Late checkout"


@pytest.mark.negative
def test_deleting_twice_is_rejected(booker: BookerClient, booking_payload: dict):
    """The second delete has nothing to remove, and the service refuses it."""
    created = booker.create_booking({**booking_payload, "firstname": "Twice"})
    booking_id = created.json()["bookingid"]
    assert booker.delete_booking(booking_id).status_code == 201
    assert booker.delete_booking(booking_id).status_code == 405


@pytest.mark.negative
def test_unknown_route_returns_404(booker: BookerClient):
    assert booker.raw_get("/no-such-endpoint").status_code == 404


@pytest.mark.positive
def test_booking_response_is_json(booker: BookerClient, booking):
    booking_id, _ = booking
    assert booker.get_booking(booking_id).headers["Content-Type"].startswith("application/json")


@pytest.mark.positive
def test_booking_list_responds_quickly(booker: BookerClient):
    assert booker.list_bookings().elapsed.total_seconds() < 10
