from __future__ import annotations

from pathlib import Path

from .catalog.service_discovery import ServiceDiscovery
from .catalog.downloader import CatalogDownloader
from .catalog.parser import CatalogParser
from .catalog.extractor import CatalogExtractor
from .catalog.validator import CatalogValidator
from .output.writer import CatalogWriter


class CatalogGenerator:

    def __init__(
        self,
        cache_dir: Path,
        output_file: Path,
        refresh: bool = False,
        workers: int = 16,
    ) -> None:

        self._downloader = CatalogDownloader(
            cache_dir=cache_dir,
            workers=workers,
            refresh=refresh,
        )

        self._parser = CatalogParser()
        self._extractor = CatalogExtractor()
        self._validator = CatalogValidator()
        self._writer = CatalogWriter()

        self._output = output_file

    def generate(self) -> None:

        pages = self._downloader.download()

        print(f"\nPages downloaded: {len(pages)}\n")

        actions = []

        for page in pages:

            parsed = self._parser.parse(page)

            from collections import Counter

            counter = Counter(
                a.name for a in parsed.actions
            )

            duplicates = [
                name
                for name, qty in counter.items()
                if qty > 1
            ]

            if duplicates:

                print("\n")
                print(page.parent.name)

                for name in duplicates:

                    print(
                        "DUPLICATE:",
                        name,
                    )

            print(
                f"{page.parent.name:<40}"
                f" Actions={len(parsed.actions):4}"
                f" Resources={len(parsed.resources):3}"
            )

            extracted = self._extractor.extract(parsed)

            print(
                f"{'':40}"
                f" Extracted={len(extracted):4}"
            )

            actions.extend(extracted)

        print(f"\nTotal extracted actions: {len(actions)}\n")

        self._validator.validate(actions)

        self._writer.write(
            actions,
            self._output,
        )
