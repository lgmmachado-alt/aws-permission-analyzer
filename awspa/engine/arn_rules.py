from __future__ import annotations

from awspa.models import CloudTrailEvent
from awspa.models import ResourceReference

from .resource_extractors import DEFAULT_EXTRACTORS
from .resource_extractors.base import ResourceExtractor


class ResourceResolver:
    """
    Resolve os recursos AWS utilizados por um evento CloudTrail.

    O resolver delega a identificação dos recursos aos extractors
    especializados e consolida os resultados.
    """

    def __init__(
        self,
        extractors: list[ResourceExtractor] | None = None,
    ) -> None:

        self._extractors = extractors or DEFAULT_EXTRACTORS

    def resolve(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:
        """
        Retorna todos os recursos identificados para o evento.

        Caso nenhum extractor encontre recursos, uma lista vazia
        é retornada. O LeastPrivilegeGenerator decidirá utilizar
        Resource="*" nesse cenário.
        """

        resources: list[ResourceReference] = []

        for extractor in self._extractors:

            if not extractor.supports(event):
                continue

            extracted = extractor.extract(event)

            if extracted:
                resources.extend(extracted)

        return self._deduplicate(resources)

    @staticmethod
    def _deduplicate(
        resources: list[ResourceReference],
    ) -> list[ResourceReference]:
        """
        Remove recursos duplicados preservando a ordem.
        """

        unique: list[ResourceReference] = []
        seen: set[str] = set()

        for resource in resources:

            if resource.arn in seen:
                continue

            seen.add(resource.arn)
            unique.append(resource)

        return unique
