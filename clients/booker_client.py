from __future__ import annotations

from typing import Any

import requests

from clients.recording import new_session


class BookerClient:
    """Thin client for the restful-booker demo API."""

    def __init__(self, base_url: str, timeout: int = 20) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = new_session({"Content-Type": "application/json", "Accept": "application/json"})

    def authenticate(self, username: str, password: str) -> requests.Response:
        r = self.session.post(
            f"{self.base_url}/auth", json={"username": username, "password": password}, timeout=self.timeout
        )
        if "token" in r.json():
            self.session.headers["Cookie"] = f"token={r.json()['token']}"
        return r

    def ping(self) -> requests.Response:
        return self.session.get(f"{self.base_url}/ping", timeout=self.timeout)

    def list_bookings(self, **filters: Any) -> requests.Response:
        return self.session.get(f"{self.base_url}/booking", params=filters, timeout=self.timeout)

    def create_booking(self, payload: dict) -> requests.Response:
        return self.session.post(f"{self.base_url}/booking", json=payload, timeout=self.timeout)

    def get_booking(self, booking_id: int) -> requests.Response:
        return self.session.get(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def update_booking(self, booking_id: int, payload: dict) -> requests.Response:
        return self.session.put(f"{self.base_url}/booking/{booking_id}", json=payload, timeout=self.timeout)

    def patch_booking(self, booking_id: int, payload: dict) -> requests.Response:
        return self.session.patch(f"{self.base_url}/booking/{booking_id}", json=payload, timeout=self.timeout)

    def delete_booking(self, booking_id: int) -> requests.Response:
        return self.session.delete(f"{self.base_url}/booking/{booking_id}", timeout=self.timeout)

    def raw_get(self, path: str) -> requests.Response:
        """GET an arbitrary path, for health and unknown-route checks."""
        return self.session.get(f"{self.base_url}{path}", timeout=self.timeout)

    def anonymous(self) -> requests.Session:
        """A session with no auth token, for negative tests."""
        return new_session({"Content-Type": "application/json", "Accept": "application/json"})
