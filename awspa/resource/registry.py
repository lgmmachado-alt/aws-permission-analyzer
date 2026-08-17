from collections import defaultdict
from collections.abc import Iterable

from awspa.resource.extractors.base import BaseExtractor


class ExtractorRegistry:
    """
    Registry of resource extractors organized by AWS service.
    """

    def __init__(self) -> None:
        self._registry: dict[str, list[BaseExtractor]] = defaultdict(list)

    def register(self, extractor: BaseExtractor) -> None:
        """
        Registers an extractor for its AWS service.
        """
        self._registry[extractor.service].append(extractor)

    def get(self, service: str) -> list[BaseExtractor]:
        """
        Returns all extractors for a service.
        """
        return self._registry.get(service, [])

    def services(self) -> Iterable[str]:
        """
        Returns all registered services.
        """
        return self._registry.keys()
