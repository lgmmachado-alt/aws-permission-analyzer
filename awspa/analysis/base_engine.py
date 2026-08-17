from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable

from awspa.core.permission_analysis import PermissionAnalysis


class AnalysisEngine(ABC):

    @abstractmethod
    def analyze(
        self,
        analyses: Iterable[PermissionAnalysis],
    ) -> list[PermissionAnalysis]:
        ...
