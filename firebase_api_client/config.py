from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path


DEFAULT_CONFIG_PATH = Path("config.json")


@dataclass(slots=True)
class FirebaseConfig:
    api_key: str
    database_url: str
    email: str | None = None
    password: str | None = None
    timeout_seconds: int = 30

    @property
    def identity_toolkit_url(self) -> str:
        return (
            "https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword"
            f"?key={self.api_key}"
        )


def load_config(config_path: str | os.PathLike[str] = DEFAULT_CONFIG_PATH) -> FirebaseConfig:
    path = Path(config_path)
    data = {}

    if path.exists():
        with path.open("r", encoding="utf-8") as file_handle:
            data = json.load(file_handle)

    firebase_data = data.get("firebase", {})

    api_key = os.getenv("FIREBASE_API_KEY", firebase_data.get("api_key", "")).strip()
    database_url = os.getenv(
        "FIREBASE_DATABASE_URL", firebase_data.get("database_url", "")
    ).strip()
    email = os.getenv("FIREBASE_EMAIL", firebase_data.get("email") or "").strip() or None
    password = (
        os.getenv("FIREBASE_PASSWORD", firebase_data.get("password") or "").strip() or None
    )
    timeout_seconds = int(
        os.getenv(
            "FIREBASE_TIMEOUT_SECONDS",
            firebase_data.get("timeout_seconds", 30),
        )
    )

    if not api_key:
        raise ValueError("Firebase API key is required in config.json or FIREBASE_API_KEY.")
    if not database_url:
        raise ValueError(
            "Firebase database URL is required in config.json or FIREBASE_DATABASE_URL."
        )
    if (email and not password) or (password and not email):
        raise ValueError(
            "Firebase email and password must both be provided together when authentication is enabled."
        )

    return FirebaseConfig(
        api_key=api_key,
        database_url=database_url.rstrip("/"),
        email=email,
        password=password,
        timeout_seconds=timeout_seconds,
    )
