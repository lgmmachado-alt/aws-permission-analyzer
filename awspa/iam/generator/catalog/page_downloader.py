from __future__ import annotations

from pathlib import Path
import requests

from .service_discovery import ServiceReference


class PageDownloader:

    def __init__(
        self,
        cache_dir: Path,
        timeout: int = 30,
        force_refresh: bool = False,
    ) -> None:

        self._cache_dir = cache_dir
        self._timeout = timeout
        self._force_refresh = force_refresh

        self._cache_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def download(
        self,
        service: ServiceReference,
    ) -> Path:

        destination = (
            self._cache_dir /
            f"{service.service}.html"
        )

        if (
            destination.exists()
            and not self._force_refresh
        ):
            return destination

        response = requests.get(
            service.url,
            timeout=self._timeout,
        )

        response.raise_for_status()

        destination.write_text(
            response.text,
            encoding="utf-8",
        )

        return destination
