"""
Filename Builder

Builds output filenames for reports and policies.
"""

from __future__ import annotations

import re


class FilenameBuilder:
    """
    Builds standardized output filenames.
    """

    @staticmethod
    def sanitize(value: str) -> str:
        """
        Converts a value into a filesystem-safe name.
        """
        value = value.strip()

        return re.sub(
            r"[^A-Za-z0-9._-]",
            "-",
            value,
        )

    @classmethod
    def build_base_name(
        cls,
        account_id: str,
        identity: str,
    ) -> str:

        return (
            f"{account_id}-"
            f"{cls.sanitize(identity)}"
        )

    @classmethod
    def policy(
        cls,
        account_id: str,
        identity: str,
    ) -> str:

        return (
            "output/"
            f"least-privilege-"
            f"{cls.build_base_name(account_id, identity)}.json"
        )

    @classmethod
    def report(
        cls,
        account_id: str,
        identity: str,
    ) -> str:

        return (
            "output/"
            f"report-"
            f"{cls.build_base_name(account_id, identity)}.html"
        )
