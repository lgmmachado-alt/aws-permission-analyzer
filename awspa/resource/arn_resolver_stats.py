from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ARNResolverStats:
    resources_field: int = 0
    request_parameters: int = 0
    response_elements: int = 0

    unresolved: int = 0

    unresolved_actions: Counter[str] = field(
        default_factory=Counter
    )

    samples: dict[str, dict[str, Any]] = field(
        default_factory=dict
    )
