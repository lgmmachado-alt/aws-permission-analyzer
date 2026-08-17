from __future__ import annotations

from collections.abc import Iterable

from awspa.analysis.base_engine import AnalysisEngine
from awspa.analysis.resource_engine import ResourceEngine
from awspa.analysis.usage_engine import UsageEngine
from awspa.core.permission_analysis import PermissionAnalysis


class AnalysisPipeline:
    """
    Executes all analysis engines in sequence.
    """

    def __init__(
        self,
        engines: list[AnalysisEngine] | None = None,
    ) -> None:

        self._engines = engines or [
            UsageEngine(),
            ResourceEngine(),
        ]

    def run(
        self,
        analyses: Iterable[PermissionAnalysis],
    ) -> list[PermissionAnalysis]:

        result = list(analyses)

        for engine in self._engines:
            result = engine.analyze(result)

        return result
