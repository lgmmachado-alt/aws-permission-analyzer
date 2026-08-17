from __future__ import annotations

from dataclasses import dataclass

from awspa.output.output_result import OutputResult

from .models import LeastPrivilegeStatistics
from .report import LeastPrivilegeReport


@dataclass(slots=True)
class LeastPrivilegeResult:

    output: OutputResult

    statistics: LeastPrivilegeStatistics

    report: LeastPrivilegeReport | None = None

    @property
    def document(self) -> dict:
        return self.output.document

    @property
    def validation(self):
        return self.output.validation

    @property
    def policy(self):
        return self.output.policy
