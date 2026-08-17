from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import as_completed
from pathlib import Path

from .client import CatalogClient
from .client import CatalogClient
from .service_discovery import ServiceDiscovery
from .service_discovery import ServiceReference
from .service_discovery import ServiceReference


class CatalogDownloader:

    def __init__(
        self,
        cache_dir: Path,
        workers: int = 16,
        refresh: bool = False,
    ) -> None:

        self._client = CatalogClient()
        self._discovery = ServiceDiscovery()

        self._cache_dir = cache_dir
        self._workers = workers
        self._refresh = refresh

        self._cache_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def download(self) -> list[Path]:

        services = self._discovery.discover()

        downloaded: list[Path] = []

        with ThreadPoolExecutor(
            max_workers=self._workers,
        ) as executor:

            futures = {
                executor.submit(
                    self._download_service,
                    service,
                ): service
                for service in services
            }

            for future in as_completed(
                futures
            ):

                downloaded.append(
                    future.result()
                )

        downloaded.sort()

        return downloaded

    def _download_service(
        self,
        service: ServiceReference,
    ) -> Path:

        directory = (
            self._cache_dir /
            service.service
        )

        directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        html = (
            directory /
            "page.html"
        )

        if (
            html.exists()
            and not self._refresh
        ):
            return html

        page = self._client.get(
            service.url
        )

        html.write_text(
            page,
            encoding="utf-8",
        )

        return html
