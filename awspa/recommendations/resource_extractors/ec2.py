"""
Helpers para localizar valores em eventos CloudTrail.

Não possuem conhecimento de serviços AWS.
Apenas percorrem estruturas JSON recursivamente.
"""

from __future__ import annotations

from collections.abc import Iterable


class Helper:
    @staticmethod
    def find_values(data: object, *keys: str) -> list[str]:
        """
        Procura recursivamente por qualquer uma das chaves informadas.

        Exemplo:

            Helper.find_values(event.raw_event, "instanceId")

        Retorna todos os valores encontrados.
        """

        results: list[str] = []

        def walk(node: object) -> None:

            if isinstance(node, dict):

                for key, value in node.items():

                    if key in keys:

                        Helper._collect(value, results)

                    walk(value)

            elif isinstance(node, list):

                for item in node:
                    walk(item)

        walk(data)

        return Helper.unique(results)

    @staticmethod
    def _collect(value: object, results: list[str]) -> None:

        if value is None:
            return

        if isinstance(value, str):

            value = value.strip()

            if value:
                results.append(value)

            return

        if isinstance(value, dict):

            for item in value.values():
                Helper._collect(item, results)

            return

        if (
            isinstance(value, Iterable)
            and not isinstance(value, (str, bytes))
        ):

            for item in value:
                Helper._collect(item, results)

    @staticmethod
    def unique(values: list[str]) -> list[str]:

        seen: set[str] = set()
        unique: list[str] = []

        for value in values:

            if value in seen:
                continue

            seen.add(value)
            unique.append(value)

        return unique
