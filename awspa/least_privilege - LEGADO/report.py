from __future__ import annotations

from dataclasses import dataclass

from .models import LeastPrivilegeStatistics


@dataclass(slots=True)
class LeastPrivilegeReport:

    filename: str

    statistics: LeastPrivilegeStatistics

    preview: list[str]
