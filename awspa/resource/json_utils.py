"""
AWS Permission Analyzer

JSON Utilities

Utilities for safely navigating CloudTrail events.
"""

from __future__ import annotations


class JsonUtils:

    # =========================================================

    @staticmethod
    def get(
        data: dict | None,
        *paths: str,
    ):
        """
        Returns the first value found among the supplied paths.

        Example

            JsonUtils.get(
                event,
                "requestParameters.bucketName",
                "responseElements.bucketName",
            )
        """

        if not data:
            return None

        for path in paths:

            value = JsonUtils._walk(
                data,
                path,
            )

            if value not in (
                None,
                "",
                [],
                {},
            ):
                return value

        return None

    # =========================================================

    @staticmethod
    def _walk(
        current,
        path: str,
    ):

        for part in path.split("."):

            #
            # array[index]
            #
            if "[" in part:

                name = part[: part.index("[")]

                index = int(
                    part[
                        part.index("[") + 1 :
                        part.index("]")
                    ]
                )

                current = current.get(
                    name,
                    [],
                )

                if not isinstance(
                    current,
                    list,
                ):
                    return None

                if index >= len(current):
                    return None

                current = current[index]

                continue

            #
            # dict
            #
            if not isinstance(
                current,
                dict,
            ):
                return None

            current = current.get(part)

            if current is None:
                return None

        return current
