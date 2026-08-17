from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from .models import Finding


class FindingRule(ABC):

    @abstractmethod
    def evaluate(
        self,
        results,
    ) -> list[Finding]:
        """
        Evaluate the analysis results and return
        zero or more findings.
        """
        raise NotImplementedError
