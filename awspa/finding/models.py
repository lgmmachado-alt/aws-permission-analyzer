from __future__ import annotations

from dataclasses import dataclass, field


# ======================================================================
# Finding
# ======================================================================

@dataclass(slots=True)
class Finding:

    severity: str

    category: str

    title: str

    description: str

    recommendation: str

    icon: str = ""


# ======================================================================
# Collection
# ======================================================================

@dataclass(slots=True)
class FindingCollection:

    findings: list[Finding] = field(
        default_factory=list
    )

    # ---------------------------------------------------------

    def add(
        self,
        finding: Finding,
    ):

        self.findings.append(
            finding
        )

    # ---------------------------------------------------------

    @property
    def total(self) -> int:

        return len(
            self.findings
        )

    # ---------------------------------------------------------

    @property
    def high(self) -> int:

        return sum(

            1

            for finding in self.findings

            if finding.severity == "HIGH"

        )

    # ---------------------------------------------------------

    @property
    def medium(self) -> int:

        return sum(

            1

            for finding in self.findings

            if finding.severity == "MEDIUM"

        )

    # ---------------------------------------------------------

    @property
    def low(self) -> int:

        return sum(

            1

            for finding in self.findings

            if finding.severity == "LOW"

        )
