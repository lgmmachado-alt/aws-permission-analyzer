from __future__ import annotations

from requests import Session
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class CatalogClient:

    def __init__(
        self,
        timeout: int = 30,
    ) -> None:

        self._timeout = timeout

        retry = Retry(
            total=5,
            connect=5,
            read=5,
            backoff_factor=1,
            status_forcelist=(
                429,
                500,
                502,
                503,
                504,
            ),
            allowed_methods=frozenset(
                {
                    "GET",
                }
            ),
        )

        adapter = HTTPAdapter(
            max_retries=retry,
            pool_connections=20,
            pool_maxsize=20,
        )

        self._session = Session()

        self._session.mount(
            "https://",
            adapter,
        )

        self._session.headers.update(
            {
                "User-Agent": (
                    "AWSPermissionAnalyzer/"
                    "2.0"
                )
            }
        )

    def get(
        self,
        url: str,
    ) -> str:

        response = self._session.get(
            url,
            timeout=self._timeout,
        )

        response.raise_for_status()

        return response.text
