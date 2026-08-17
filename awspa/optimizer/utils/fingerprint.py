"""
Fingerprint utilities.

Provides deterministic fingerprints for Python objects.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any


class Fingerprint:
    """
    Generates deterministic fingerprints for Python objects.
    """

    @staticmethod
    def create(obj: Any) -> str:
        """
        Generate a SHA-256 fingerprint.

        Args:
            obj: Serializable Python object.

        Returns:
            Hexadecimal fingerprint.
        """
        payload = json.dumps(
            obj,
            sort_keys=True,
            separators=(",", ":"),
        )

        return hashlib.sha256(payload.encode("utf-8")).hexdigest()
