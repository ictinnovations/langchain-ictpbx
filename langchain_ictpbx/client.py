"""Thin client for the ICTCore REST API used by the ICTPBX LangChain tools."""

from __future__ import annotations

from typing import Any, Optional

import requests


class ICTPBXClient:
    """Minimal ICTPBX / ICTCore REST client.

    ICTCore authenticates with a JWT returned by ``POST /authenticate`` and reads
    it back from the standard ``Authorization`` header. Login is by email.
    """

    def __init__(
        self,
        base_url: str,
        username: str,
        password: str,
        verify_tls: bool = True,
        timeout: int = 30,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self._username = username
        self._password = password
        self.verify_tls = verify_tls
        self.timeout = timeout
        self._token: Optional[str] = None

    def _authenticate(self) -> str:
        resp = requests.post(
            f"{self.base_url}/authenticate",
            json={"username": self._username, "password": self._password},
            verify=self.verify_tls,
            timeout=self.timeout,
        )
        resp.raise_for_status()
        token = resp.json().get("token")
        if not token:
            raise RuntimeError("ICTCore authenticate returned no token")
        self._token = token
        return token

    def request(self, method: str, path: str, **kwargs: Any) -> Any:
        if self._token is None:
            self._authenticate()

        def _do() -> requests.Response:
            headers = {"Authorization": f"Bearer {self._token}"}
            if "files" not in kwargs and "data" not in kwargs:
                headers["Content-Type"] = "application/json"
            return requests.request(
                method, f"{self.base_url}/{path.lstrip('/')}", headers=headers,
                verify=self.verify_tls, timeout=self.timeout, **kwargs,
            )

        resp = _do()
        if resp.status_code == 401:
            self._authenticate()
            resp = _do()
        resp.raise_for_status()
        if resp.content:
            try:
                return resp.json()
            except ValueError:
                return resp.text
        return None

    # ---- read operations (verified against a live ICTPBX server) ---------
    def extensions(self) -> Any:
        return self.request("GET", "/extensions")

    def dids(self) -> Any:
        return self.request("GET", "/dids")

    def providers(self) -> Any:
        return self.request("GET", "/providers")

    def pbx_statistics(self) -> Any:
        return self.request("GET", "/pbx_statistics")

    def tenants(self) -> Any:
        return self.request("GET", "/tenants")
