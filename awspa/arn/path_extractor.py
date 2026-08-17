"""
AWS Permission Analyzer

Generic JSON path extractor for CloudTrail events.

Supports paths like:

    requestParameters.groupId
    requestParameters.groupIds[]
    responseElements.instancesSet.items[].instanceId
    resources[].ARN
"""

from __future__ import annotations

from typing import Any


class PathExtractor:
    """
    Extract values from nested dictionaries/lists using a
    simplified JSON path syntax.

    Supported syntax:

        field
        field.subfield
        field[]
        field[].subfield
    """

    @classmethod
    def extract(
        cls,
        *,
        document: dict[str, Any],
        path: str | None = None,
        paths: list[str] | None = None,
    ) -> list[Any]:
        """
        Extract values from one or more JSON paths.

        Supports both:

            path="requestParameters.roleName"

        and

            paths=[
                "requestParameters.roleName",
                "responseElements.role.roleName",
            ]
        """

        if not document:
            return []

        #
        # Backward compatibility.
        #

        if path is not None:
            paths = [path]

        if not paths:
            return []

        values: list[Any] = []

        for current_path in paths:
            values.extend(
                cls._extract_single(
                    document=document,
                    path=current_path,
                )
            )

        #
        # Remove duplicates while preserving order.
        #

        unique: list[Any] = []

        for value in values:
            if value not in unique:
                unique.append(value)

        return unique

    @classmethod
    def _extract_single(
        cls,
        *,
        document: dict[str, Any],
        path: str,
    ) -> list[Any]:

        current: list[Any] = [document]

        for token in path.split("."):

            next_values: list[Any] = []

            is_array = token.endswith("[]")

            key = token[:-2] if is_array else token

            for value in current:

                if not isinstance(value, dict):
                    continue

                child = value.get(key)

                if child is None:
                    continue

                #
                # Array
                #

                if is_array:

                    if isinstance(child, list):
                        next_values.extend(child)
                    else:
                        next_values.append(child)

                #
                # Object
                #

                else:
                    next_values.append(child)

            current = next_values

            if not current:
                break

        return [
            value
            for value in current
            if value not in (
                None,
                "",
            )
        ]
