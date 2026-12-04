"""Test configuration from environment variables (optionally a local .env file)."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    booker_url: str
    posts_url: str
    booker_user: str
    booker_password: str
    timeout: int


def load_settings() -> Settings:
    return Settings(
        booker_url=os.getenv("BOOKER_URL", "https://restful-booker.herokuapp.com"),
        posts_url=os.getenv("POSTS_URL", "https://jsonplaceholder.typicode.com"),
        booker_user=os.getenv("BOOKER_USER", "admin"),
        booker_password=os.getenv("BOOKER_PASSWORD", ""),
        timeout=int(os.getenv("TIMEOUT", "20")),
    )
