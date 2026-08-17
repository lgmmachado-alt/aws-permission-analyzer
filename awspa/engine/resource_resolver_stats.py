"""
Resource Resolver Statistics

Responsável por armazenar métricas da resolução de recursos do
CloudTrail durante a execução do Permission Analyzer.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field


@dataclass(slots=True)
class ResourceResolverStats:
    """
    Estatísticas de execução do ResourceResolver.
    """

    #
    # Eventos
    #
    events: int = 0
    resolved: int = 0
    unresolved: int = 0

    #
    # Extractors utilizados
    #
    extractor_hits: Counter[str] = field(default_factory=Counter)

    #
    # Permissões que não tiveram recurso identificado
    #
    unresolved_actions: Counter[str] = field(default_factory=Counter)

    #
    # Amostras para depuração
    #
    samples: dict[str, dict] = field(default_factory=dict)

    @property
    def coverage(self) -> float:
        if self.events == 0:
            return 0.0
        return (self.resolved / self.events) * 100.0

    def add_resolved(self, extractor: str) -> None:
        self.events += 1
        self.resolved += 1
        self.extractor_hits[extractor] += 1

    def add_unresolved(self, permission: str, raw_event: dict) -> None:
        self.events += 1
        self.unresolved += 1
        self.unresolved_actions[permission] += 1

        if permission not in self.samples:
            self.samples[permission] = raw_event

    def reset(self) -> None:
        self.events = 0
        self.resolved = 0
        self.unresolved = 0

        self.extractor_hits.clear()
        self.unresolved_actions.clear()
        self.samples.clear()
