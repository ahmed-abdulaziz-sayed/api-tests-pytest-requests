import requests


def test_unknown_booking_returns_404(booker):
    assert booker.get_booking(99999999).status_code == 404


def test_write_without_token_is_rejected(booker, booking):
    booking_id, payload = booking
    r = requests.put(
        f"{booker.base_url}/booking/{booking_id}",
        json=payload,
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        timeout=20,
    )
    assert r.status_code == 403


def test_bad_credentials_do_not_return_a_token():
    r = requests.post(
        "https://restful-booker.herokuapp.com/auth",
        json={"username": "admin", "password": "wrong"},
        timeout=20,
    )
    assert "token" not in r.json()
