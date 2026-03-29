from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests

from .config import FirebaseConfig


class FirebaseAuthError(RuntimeError):
    pass


@dataclass(slots=True)
class AuthSession:
    id_token: str
    refresh_token: str | None = None
    local_id: str | None = None


class FirebaseRestClient:
    def __init__(self, config: FirebaseConfig) -> None:
        self.config = config
        self.session = requests.Session()
        self.auth_session: AuthSession | None = None

        if self.config.email and self.config.password:
            self.authenticate()

    def authenticate(self) -> AuthSession:
        if not self.config.email or not self.config.password:
            raise FirebaseAuthError(
                "Firebase email/password credentials are required to authenticate."
            )

        response = self.session.post(
            self.config.identity_toolkit_url,
            json={
                "email": self.config.email,
                "password": self.config.password,
                "returnSecureToken": True,
            },
            timeout=self.config.timeout_seconds,
        )

        if not response.ok:
            raise FirebaseAuthError(
                f"Firebase authentication failed: {response.status_code} {response.text}"
            )

        payload = response.json()
        self.auth_session = AuthSession(
            id_token=payload["idToken"],
            refresh_token=payload.get("refreshToken"),
            local_id=payload.get("localId"),
        )
        return self.auth_session

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        return self._request("GET", path, params=params)

    def post(self, path: str, data: Any) -> Any:
        return self._request("POST", path, json=data)

    def put(self, path: str, data: Any) -> Any:
        return self._request("PUT", path, json=data)

    def patch(self, path: str, data: Any) -> Any:
        return self._request("PATCH", path, json=data)

    def delete(self, path: str) -> Any:
        return self._request("DELETE", path)

    def _build_url(self, path: str) -> str:
        normalized_path = path.strip("/")
        return f"{self.config.database_url}/{normalized_path}.json" if normalized_path else (
            f"{self.config.database_url}/.json"
        )

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        params = dict(kwargs.pop("params", {}) or {})

        if self.auth_session is not None:
            params["auth"] = self.auth_session.id_token

        response = self.session.request(
            method=method,
            url=self._build_url(path),
            params=params,
            timeout=self.config.timeout_seconds,
            **kwargs,
        )
        response.raise_for_status()

        if not response.text:
            return None

        return response.json()
