"""
AWS Permission Analyzer

CloudTrail Event Catalog
"""

from __future__ import annotations

from collections import Counter

from awspa.models import CloudTrailEvent


class CloudTrailCatalog:
    """
    Gera estatísticas de eventos do CloudTrail.

    Não conhece AWS.
    Não conhece S3.
    Não conhece Scanner.

    Trabalha apenas com CloudTrailEvent.
    """

    def build(
        self,
        events: list[CloudTrailEvent],
    ) -> dict[str, Counter]:

        services: dict[str, Counter] = {}

        for event in events:

            counter = services.setdefault(
                event.service,
                Counter(),
            )

            counter[event.action] += 1

        return services
