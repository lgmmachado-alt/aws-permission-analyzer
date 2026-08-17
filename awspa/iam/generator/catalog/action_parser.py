from __future__ import annotations

from bs4 import Tag

from ..models.parsed_service import (
    ParsedAction,
    ParsedService,
)

from .html_table import HtmlTableParser


class ActionParser:

    def __init__(self) -> None:
        self._table_parser = HtmlTableParser()

    def parse(
        self,
        table: Tag,
        parsed: ParsedService,
    ) -> None:

        html_table = self._table_parser.parse(table)

        index = self._header_index(
            html_table.headers,
        )

        #
        # índice para evitar ações duplicadas
        #
        actions: dict[str, ParsedAction] = {
            action.name: action
            for action in parsed.actions
        }

        current: ParsedAction | None = None

        for row in html_table.rows:

            name = self._text(
                row[index["name"]]
            )

            if name:

                current = actions.get(name)

                if current is None:

                    current = ParsedAction(
                        name=name,
                        description=self._text(
                            row[index["description"]]
                        ),
                        access_level=self._text(
                            row[index["access_level"]]
                        ),
                        resource_types=[],
                        condition_keys=[],
                        dependent_actions=[],
                    )

                    parsed.actions.append(current)
                    actions[name] = current

            if current is None:
                continue

            current.resource_types = self._merge(
                current.resource_types,
                self._split(
                    row[index.get("resource_types")]
                ),
            )

            current.condition_keys = self._merge(
                current.condition_keys,
                self._split(
                    row[index.get("condition_keys")]
                ),
            )

            if "dependent_actions" in index:

                current.dependent_actions = self._merge(
                    current.dependent_actions,
                    self._split(
                        row[index["dependent_actions"]]
                    ),
                )

    def _header_index(
        self,
        headers: list[str],
    ) -> dict[str, int]:

        mapping: dict[str, int] = {}

        for i, header in enumerate(headers):

            value = header.casefold()

            if "actions" in value:
                mapping["name"] = i

            elif "description" in value:
                mapping["description"] = i

            elif "resource types" in value:
                mapping["resource_types"] = i

            elif "condition keys" in value:
                mapping["condition_keys"] = i

            elif "access level" in value:
                mapping["access_level"] = i

            elif "dependent actions" in value:
                mapping["dependent_actions"] = i

        return mapping

    @staticmethod
    def _text(
        cell: Tag | None,
    ) -> str:

        if cell is None:
            return ""

        return " ".join(
            cell.stripped_strings
        ).strip()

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

    @staticmethod
    def _merge(
        current: list[str],
        new: list[str],
    ) -> list[str]:

        for value in new:

            if value not in current:
                current.append(value)

        return current
