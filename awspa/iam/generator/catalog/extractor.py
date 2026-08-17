from __future__ import annotations

from ..models.action import (
    Action,
    ResourceType,
)
from ..models.parsed_service import (
    ParsedService,
)

from .path_resolver import PathResolver
from .resource_builders import RESOURCE_BUILDERS
from .resource_paths import OBSERVED_RESOURCE_TYPES


class CatalogExtractor:

    def __init__(
        self,
        path_resolver: PathResolver | None = None,
    ) -> None:

        self._path_resolver = (
            path_resolver
            if path_resolver is not None
            else PathResolver()
        )

    # ---------------------------------------------------------

    def extract(
        self,
        parsed: ParsedService,
    ) -> list[Action]:

        actions: list[Action] = []

        service = self._normalize_service(
            parsed.service,
        )

        for item in parsed.actions:

            resources = self._resolve_resources(
                service=service,
                action=item.name,
                names=item.resource_types,
                parsed=parsed,
            )

            observed_resources = (
                self._resolve_observed_resources(
                    service=service,
                    action=item.name,
                    parsed=parsed,
                )
            )

            resources = self._merge_resources(
                resources,
                observed_resources,
            )

            supports_resource = bool(
                item.resource_types
            )

            actions.append(
                Action(
                    action=f"{service}:{item.name}",
                    service=service,
                    access_level=item.access_level,
                    supports_resource=supports_resource,
                    resource_types=resources,
                    supports_conditions=(
                        len(item.condition_keys) > 0
                    ),
                    condition_keys=item.condition_keys,
                    dependent_actions=item.dependent_actions,
                    description=item.description,
                )
            )

        actions.sort(
            key=lambda a: a.action,
        )

        return actions

    # ---------------------------------------------------------

    def _resolve_resources(
        self,
        service: str,
        action: str,
        names: list[str],
        parsed: ParsedService,
    ) -> list[ResourceType]:

        resources: list[ResourceType] = []

        for name in names:

            lookup = name.rstrip("*")

            definition = parsed.resources.get(
                lookup,
            )

            if definition is None:
                continue

            builder = self._resolve_builder(
                service=service,
                resource_name=definition.name,
            )

            paths = self._path_resolver.resolve(
                service=service,
                action=action,
                resource_type=definition.name,
            )

            resources.append(
                ResourceType(
                    name=definition.name,
                    arn_pattern=definition.arn_pattern,
                    builder=builder,
                    paths=paths,
                )
            )

        return resources

    # ---------------------------------------------------------

    def _resolve_observed_resources(
        self,
        service: str,
        action: str,
        parsed: ParsedService,
    ) -> list[ResourceType]:

        names = OBSERVED_RESOURCE_TYPES.get(
            (
                service,
                action,
            ),
            [],
        )

        resources: list[ResourceType] = []

        for name in names:

            definition = parsed.resources.get(
                name,
            )

            if definition is not None:

                arn_pattern = (
                    definition.arn_pattern
                )

            else:

                arn_pattern = ""

            builder = self._resolve_builder(
                service=service,
                resource_name=name,
            )

            paths = self._path_resolver.resolve(
                service=service,
                action=action,
                resource_type=name,
            )

            resources.append(
                ResourceType(
                    name=name,
                    arn_pattern=arn_pattern,
                    builder=builder,
                    paths=paths,
                )
            )

        return resources

    # ---------------------------------------------------------

    @staticmethod
    def _resolve_builder(
        service: str,
        resource_name: str,
    ) -> str | None:

        builder = RESOURCE_BUILDERS.get(
            f"{service}.{resource_name}"
        )

        if builder is not None:
            return builder

        return RESOURCE_BUILDERS.get(
            resource_name,
        )

    # ---------------------------------------------------------

    @staticmethod
    def _merge_resources(
        resources: list[ResourceType],
        observed: list[ResourceType],
    ) -> list[ResourceType]:

        result: list[ResourceType] = list(
            resources
        )

        existing = {
            resource.name
            for resource in result
        }

        for resource in observed:

            if resource.name in existing:
                continue

            result.append(resource)
            existing.add(resource.name)

        return result

    # ---------------------------------------------------------

    @staticmethod
    def _normalize_service(
        service: str,
    ) -> str:

        mapping = {
            "amazonec2": "ec2",
            "amazons3": "s3",
            "awsidentityandaccessmanagementiam": "iam",
            "awssts": "sts",
            "awskms": "kms",
            "awslambda": "lambda",
            "amazondynamodb": "dynamodb",
            "amazonrds": "rds",
            "amazonelasticcomputecloud": "ec2",
        }

        return mapping.get(
            service,
            service,
        )
