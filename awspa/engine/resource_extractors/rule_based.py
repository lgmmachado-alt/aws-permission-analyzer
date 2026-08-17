from __future__ import annotations

from awspa.models import (
    CloudTrailEvent,
    ResourceReference,
)

from .base import ResourceExtractor
from .helpers import CloudTrailResourceHelper as Helper


class RuleBasedResourceExtractor(ResourceExtractor):
    """
    Extractor baseado em regras.

    Cada implementação deve informar:

        - service()
        - rules()

    O formato esperado é:

        {
            "EventName": {
                "fieldName": "resource-type"
            }
        }
    """

    def supports(
        self,
        event: CloudTrailEvent,
    ) -> bool:

        return (
            event.event_source.split(".", 1)[0]
            == self.service()
        )

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:

        event_rules = self.rules().get(
            event.event_name,
        )

        if not event_rules:
            return []

        resources: list[ResourceReference] = []

        service = self.service()

        for field, resource_type in event_rules.items():

            values = Helper.find_values(
                event.raw_event,
                field,
            )

            for value in values:

                if not isinstance(value, str):
                    continue

                value = value.strip()

                if not value:
                    continue

                resources.append(

                    ResourceReference(

                        arn="",

                        service=service,

                        resource_type=resource_type,

                        resource_id=value,

                        account=event.account_id,

                        region=event.aws_region or "",

                    )

                )

        return self._deduplicate(resources)

    def service(self) -> str:
        raise NotImplementedError

    def rules(self) -> dict[str, dict[str, str]]:
        raise NotImplementedError

    @staticmethod
    def _deduplicate(
        resources: list[ResourceReference],
    ) -> list[ResourceReference]:

        unique: list[ResourceReference] = []
        seen: set[
            tuple[
                str,
                str,
            ]
        ] = set()

        for resource in resources:

            key = (
                resource.resource_type,
                resource.resource_id,
            )

            if key in seen:
                continue

            seen.add(key)
            unique.append(resource)

        return unique
