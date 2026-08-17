from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any


class CloudTrailPathObserver:
    """
    Observes CloudTrail fixtures and reports
    request/response paths that actually occur.
    """

    def __init__(
        self,
        directory: Path,
    ) -> None:

        self._directory = directory

    # ---------------------------------------------------------

    def observe(self) -> Counter[str]:

        paths: Counter[str] = Counter()

        for file in sorted(
            self._directory.glob("*.json")
        ):

            with file.open(
                "r",
                encoding="utf-8",
            ) as fp:

                document = json.load(fp)

            self._observe_section(
                document.get(
                    "requestParameters",
                    {},
                ),
                "requestParameters",
                paths,
            )

            self._observe_section(
                document.get(
                    "responseElements",
                    {},
                ) or {},
                "responseElements",
                paths,
            )

        return paths

    # ---------------------------------------------------------

    def _observe_section(
        self,
        value: Any,
        prefix: str,
        paths: Counter[str],
    ) -> None:

        if isinstance(value, dict):

            for key, child in value.items():

                path = f"{prefix}.{key}"

                paths[path] += 1

                self._observe_section(
                    child,
                    path,
                    paths,
                )

            return

        if isinstance(value, list):

            for item in value:

                self._observe_section(
                    item,
                    f"{prefix}[]",
                    paths,
                )

    # ---------------------------------------------------------

    def files_count(self) -> int:

        return len(
            list(
                self._directory.glob("*.json")
            )
        )
