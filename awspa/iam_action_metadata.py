from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path


class IAMActionMetadata:
    """
    Provides metadata about IAM actions.

    Metadata is loaded once from metadata/iam_actions.json and cached
    for the lifetime of the process.

    Action lookups are case-insensitive.
    """

    def __init__(self) -> None:
        self._actions = self._load()

    @staticmethod
    @lru_cache(maxsize=1)
    def _load() -> dict[str, dict]:
        metadata_file = (
            Path(__file__).resolve().parent.parent
            / "metadata"
            / "iam_actions.json"
        )

        with metadata_file.open(
            "r",
            encoding="utf-8",
        ) as f:
            raw = json.load(f)

        # Normalize keys to lowercase for case-insensitive lookups.
        return {
            action.lower(): metadata
            for action, metadata in raw.items()
        }

    @staticmethod
    def _normalize(action: str) -> str:
        return action.strip().lower()

    def exists(
        self,
        action: str,
    ) -> bool:
        return self._normalize(action) in self._actions

    def supports_resource_level(
        self,
        action: str,
    ) -> bool:
        metadata = self._actions.get(self._normalize(action))

        if metadata is None:
            return False

        return metadata.get("resource_level", False)

    def resource_types(
        self,
        action: str,
    ) -> list[str]:
        metadata = self._actions.get(self._normalize(action))

        if metadata is None:
            return []

        return metadata.get("resource_types", [])

    def access_level(
        self,
        action: str,
    ) -> str:
        metadata = self._actions.get(self._normalize(action))

        if metadata is None:
            return "Unknown"

        return metadata.get("access_level", "Unknown")

    def condition_keys(
        self,
        action: str,
    ) -> list[str]:
        metadata = self._actions.get(self._normalize(action))

        if metadata is None:
            return []

        return metadata.get("condition_keys", [])

    def dependent_actions(
        self,
        action: str,
    ) -> list[str]:
        metadata = self._actions.get(self._normalize(action))

        if metadata is None:
            return []

        return metadata.get("dependent_actions", [])
