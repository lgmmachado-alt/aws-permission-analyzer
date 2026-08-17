from __future__ import annotations

from bs4 import BeautifulSoup
from bs4 import Tag

from ..models.parsed_service import ParsedService

from .action_parser import ActionParser
from .resource_parser import ResourceParser


class CatalogParser:

    def __init__(self) -> None:

        self._actions = ActionParser()
        self._resources = ResourceParser()

    from pathlib import Path

    def parse(
        self,
        page: Path,
    ) -> ParsedService:

        soup = BeautifulSoup(
            page.read_text(encoding="utf-8"),
            "html.parser",
        )

        parsed = ParsedService(
            service=page.parent.name,
            actions=[],
            resources={},
        )

        actions = self._find_table(
            soup,
            "Actions defined by",
        )

        if actions is not None:
            self._actions.parse(
                actions,
                parsed,
            )

        resources = self._find_table(
            soup,
            "Resource types defined by",
        )

        if resources is None:
            resources = self._find_table(
                soup,
                "Resource types",
            )

        if resources is not None:
            self._resources.parse(
                resources,
                parsed,
            )

        return parsed

    def _find_table(
        self,
        soup: BeautifulSoup,
        title: str,
    ) -> Tag | None:

        for heading in soup.find_all(
            (
                "h1",
                "h2",
                "h3",
                "h4",
            )
        ):

            text = " ".join(
                heading.stripped_strings
            )

            if title.casefold() not in text.casefold():
                continue

            table = heading.find_next("table")

            if table is not None:
                return table

        #
        # Fallback para páginas mais antigas
        #
        for table in soup.find_all("table"):

            header = table.find("tr")

            if header is None:
                continue

            columns = " ".join(
                header.stripped_strings
            ).casefold()

            if "actions" in columns and "description" in columns:
                if "actions defined by".casefold() in title.casefold():
                    return table

            if "resource types" in columns and "arn" in columns:
                if "resource types".casefold() in title.casefold():
                    return table

        return None
