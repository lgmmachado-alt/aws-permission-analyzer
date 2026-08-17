from __future__ import annotations

from bs4 import Tag

from ..models.parsed_service import (
    ParsedResource,
    ParsedService,
)

from .html_table import HtmlTableParser


class ResourceParser:

    def __init__(self) -> None:

        self._table_parser = HtmlTableParser()

    # ---------------------------------------------------------

    def parse(
        self,
        table: Tag,
        parsed: ParsedService,
    ) -> None:

        html_table = self._table_parser.parse(
            table,
        )

        index = self._header_index(
            html_table.headers,
        )

        required = {
            "name",
            "arn",
        }

        if not required.issubset(index):

            print(
                "WARNING: Resource table ignored. "
                f"Headers={html_table.headers}"
            )

            return

        for row in html_table.rows:

            name = self._text(
                row[index["name"]],
            )

            if not name:
                continue

            parsed.resources[name] = ParsedResource(
                name=name,
                arn=self._text(
                    row[index["arn"]],
                ),
                condition_keys=self._split(
                    row[index.get("condition_keys")],
                ),

                #
                # Filled later by CatalogExtractor.
                #
                builder=None,
                paths=[],
            )

    # ---------------------------------------------------------

    def _header_index(
        self,
        headers: list[str],
    ) -> dict[str, int]:

        mapping: dict[str, int] = {}

        for i, header in enumerate(headers):

            value = (
                header.casefold()
                .replace("*", "")
                .strip()
            )

            if (
                "resource type" in value
                or "resource types" in value
            ):
                mapping["name"] = i

            elif "arn" in value:
                mapping["arn"] = i

            elif "condition key" in value:
                mapping["condition_keys"] = i

        return mapping

    # ---------------------------------------------------------

    @staticmethod
    def _text(
        cell: Tag | None,
    ) -> str:

        if cell is None:
            return ""

        return " ".join(
            cell.stripped_strings,
        ).strip()

    # ---------------------------------------------------------

    def _split(
        self,
        cell: Tag | None,
    ) -> list[str]:

        if cell is None:
            return []

        values: list[str] = []

        for value in cell.stripped_strings:

            value = value.strip()

            if (
                value
                and value != "-"
                and value not in values
            ):
                values.append(value)

        return values
