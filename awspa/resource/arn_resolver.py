from __future__ import annotations

import re
from collections.abc import Iterable

from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.arn_resolver_stats import ARNResolverStats


ARN_PATTERN = re.compile(
    r"^arn:[^:\s]+:[^:\s]*:[^:\s]*:[0-9]*:.+$",
    re.IGNORECASE,
)


class ARNResolver:
    """
    Descobre ARNs presentes em eventos CloudTrail.

    Não conhece serviços AWS.
    Apenas procura ARNs existentes.

    Também coleta estatísticas para diagnóstico.
    """

    def __init__(self) -> None:
        self.stats = ARNResolverStats()

    # ------------------------------------------------------------------

    def resolve(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        resources: dict[str, Resource] = {}

        found = False

        #
        # resources[]
        #
        for arn in self._extract(event.resources):

            found = True
            self.stats.resources_field += 1

            resource = Resource.from_arn(arn)
            resources[resource.arn] = resource

        #
        # requestParameters
        #
        for arn in self._extract(event.request_parameters):

            found = True
            self.stats.request_parameters += 1

            resource = Resource.from_arn(arn)
            resources[resource.arn] = resource

        #
        # responseElements
        #
        for arn in self._extract(event.response_elements):

            found = True
            self.stats.response_elements += 1

            resource = Resource.from_arn(arn)
            resources[resource.arn] = resource

        #
        # Não encontramos nenhum ARN
        #
        if not found:

            self.stats.unresolved += 1

            self.stats.unresolved_actions[event.permission] += 1

            self.stats.samples.setdefault(
                event.permission,
                event.raw_event,
            )

        return list(resources.values())

    # ------------------------------------------------------------------

    def print_stats(self) -> None:

        print()
        print("=" * 60)
        print("ARN RESOLVER")
        print("=" * 60)

        print(f"Resources[] .............. {self.stats.resources_field}")
        print(f"RequestParameters ....... {self.stats.request_parameters}")
        print(f"ResponseElements ........ {self.stats.response_elements}")
        print(f"Unresolved .............. {self.stats.unresolved}")

        print()
        print("=" * 60)
        print("UNRESOLVED ACTIONS")
        print("=" * 60)

        for action, count in self.stats.unresolved_actions.most_common():
            print(f"{action:<40} {count}")

        print()

    # ------------------------------------------------------------------

    def _extract(
        self,
        value,
    ) -> Iterable[str]:

        if value is None:
            return

        if isinstance(value, str):

            if ARN_PATTERN.match(value):
                yield value

            return

        if isinstance(value, dict):

            for item in value.values():
                yield from self._extract(item)

            return

        if isinstance(value, list):

            for item in value:
                yield from self._extract(item)
