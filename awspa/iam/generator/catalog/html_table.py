from __future__ import annotations

from dataclasses import dataclass

from bs4 import Tag


@dataclass(slots=True)
class HtmlTable:

    headers: list[str]
    rows: list[list[Tag | None]]


class HtmlTableParser:

    def parse(
        self,
        table: Tag,
    ) -> HtmlTable:

        headers = self._headers(table)

        return HtmlTable(
            headers=headers,
            rows=self._rows(
                table,
                len(headers),
            ),
        )

    def _headers(
        self,
        table: Tag,
    ) -> list[str]:

        header = table.find("tr")

        if header is None:
            return []

        return [
            " ".join(cell.stripped_strings).strip()
            for cell in header.find_all(("th", "td"))
        ]

    def _rows(
        self,
        table: Tag,
        columns: int,
    ) -> list[list[Tag | None]]:

        rows: list[list[Tag | None]] = []

        #
        # coluna -> (Tag, linhas_restantes)
        #
        pending: dict[int, tuple[Tag, int]] = {}

        for tr in table.find_all("tr")[1:]:

            logical: list[Tag | None] = [None] * columns

            cells = list(
                tr.find_all(
                    "td",
                    recursive=False,
                )
            )

            cell_index = 0

            column = 0

            while column < columns:

                #
                # rowspan vindo de linhas anteriores
                #
                if column in pending:

                    cell, remaining = pending[column]

                    logical[column] = cell

                    if remaining == 1:
                        del pending[column]
                    else:
                        pending[column] = (
                            cell,
                            remaining - 1,
                        )

                    column += 1
                    continue

                if cell_index >= len(cells):
                    break

                cell = cells[cell_index]
                cell_index += 1

                rowspan = int(
                    cell.get(
                        "rowspan",
                        1,
                    )
                )

                colspan = int(
                    cell.get(
                        "colspan",
                        1,
                    )
                )

                #
                # ocupa todas as colunas do colspan
                #
                for offset in range(colspan):

                    if column + offset >= columns:
                        break

                    logical[column + offset] = cell

                    if rowspan > 1:

                        pending[column + offset] = (
                            cell,
                            rowspan - 1,
                        )

                column += colspan

            rows.append(logical)

        return rows
