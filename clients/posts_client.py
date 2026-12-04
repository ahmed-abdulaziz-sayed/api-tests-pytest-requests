from __future__ import annotations

from typing import Any

import requests

from clients.recording import new_session


class PostsClient:
    """Thin client for the JSONPlaceholder demo API."""

    def __init__(self, base_url: str, timeout: int = 20) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = new_session()

    def get(self, path: str, **params: Any) -> requests.Response:
        return self.session.get(f"{self.base_url}{path}", params=params, timeout=self.timeout)

    def post(self, path: str, payload: dict) -> requests.Response:
        return self.session.post(f"{self.base_url}{path}", json=payload, timeout=self.timeout)

    def put(self, path: str, payload: dict) -> requests.Response:
        return self.session.put(f"{self.base_url}{path}", json=payload, timeout=self.timeout)

    def delete(self, path: str) -> requests.Response:
        return self.session.delete(f"{self.base_url}{path}", timeout=self.timeout)
