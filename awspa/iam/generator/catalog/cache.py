from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path


class CatalogCache:

    def __init__(
        self,
        cache_dir: Path,
        expiration_days: int = 30,
    ) -> None:

        self._cache_dir = cache_dir
        self._expiration = timedelta(days=expiration_days)

        self._cache_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def file_path(
        self,
        service: str,
    ) -> Path:

        return self._cache_dir / f"{service}.html"

    def exists(
        self,
        service: str,
    ) -> bool:

        return self.file_path(service).exists()

    def is_expired(
        self,
        service: str,
    ) -> bool:

        file = self.file_path(service)

        if not file.exists():
            return True

        modified = datetime.fromtimestamp(
            file.stat().st_mtime
        )

        return (
            datetime.now() - modified
        ) > self._expiration

    def read(
        self,
        service: str,
    ) -> str:

        return self.file_path(service).read_text(
            encoding="utf-8"
        )

    def write(
        self,
        service: str,
        html: str,
    ) -> Path:

        file = self.file_path(service)

        file.write_text(
            html,
            encoding="utf-8",
        )

        return file

    def remove(
        self,
        service: str,
    ) -> None:

        file = self.file_path(service)

        if file.exists():
            file.unlink()

    def clear(self) -> None:

        for file in self._cache_dir.glob("*.html"):
            file.unlink()

    def cached_services(self) -> list[str]:

        return sorted(
            file.stem
            for file in self._cache_dir.glob("*.html")
        )
