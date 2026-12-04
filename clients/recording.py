"""Records every HTTP exchange of a test so a failure report can show what was sent and received."""

from __future__ import annotations

import requests

EXCHANGES: list[str] = []


def record(response: requests.Response, *args, **kwargs) -> None:
    req = response.request
    body = req.body.decode() if isinstance(req.body, bytes) else (req.body or "")
    EXCHANGES.append(
        f"{req.method} {req.url}\n  request body: {body}\n"
        f"  -> {response.status_code} in {response.elapsed.total_seconds():.2f}s\n"
        f"  response body: {response.text[:500]}"
    )


def new_session(headers: dict[str, str] | None = None) -> requests.Session:
    session = requests.Session()
    session.headers.update(headers or {})
    session.hooks["response"].append(record)
    return session
