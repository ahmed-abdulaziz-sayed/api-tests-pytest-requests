from __future__ import annotations

import json
from pathlib import Path

import pytest

from clients.booker_client import BookerClient

INVALID = json.loads((Path(__file__).parent / "data" / "invalid_bookings.json").read_text())


@pytest.mark.negative
def test_unknown_booking_returns_404(booker: BookerClient):
    assert booker.get_booking(99999999).status_code == 404


@pytest.mark.negative
@pytest.mark.parametrize("case", INVALID, ids=[c["id"] for c in INVALID])
def test_incomplete_booking_is_rejected(booker: BookerClient, booking_payload: dict, case: dict):
    payload = {k: v for k, v in booking_payload.items() if k != case["remove"]}
    r = booker.create_booking(payload)
    assert r.status_code >= 400, "an incomplete booking must not be accepted"


@pytest.mark.negative
def test_write_without_token_is_rejected(booker: BookerClient, booking):
    booking_id, payload = booking
    r = booker.anonymous().put(
        f"{booker.base_url}/booking/{booking_id}", json=payload, timeout=booker.timeout
    )
    assert r.status_code == 403


@pytest.mark.negative
def test_delete_without_token_is_rejected(booker: BookerClient, booking):
    booking_id, _ = booking
    r = booker.anonymous().delete(f"{booker.base_url}/booking/{booking_id}", timeout=booker.timeout)
    assert r.status_code == 403


@pytest.mark.negative
@pytest.mark.parametrize("user, password", [("admin", "wrong"), ("nobody", "password123"), ("", "")])
def test_bad_credentials_do_not_return_a_token(settings, user: str, password: str):
    client = BookerClient(settings.booker_url, settings.timeout)
    assert "token" not in client.authenticate(user, password).json()
