"""
AWS Permission Analyzer

Recommendation Pipeline.
"""

from __future__ import annotations

from awspa.arn.builders.bootstrap import create_registry
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver

from awspa.recommendations.builder import RecommendationBuilder
from awspa.recommendations.compiler.action_aggregator import (
    ActionAggregator,
)
from awspa.recommendations.compiler.action_collector import ActionCollector
from awspa.recommendations.compiler.metadata_resolver import MetadataResolver
from awspa.recommendations.compiler.resource_deduplicator import (
    ResourceDeduplicator,
)
from awspa.recommendations.compiler.statement_compiler import StatementCompiler
from awspa.recommendations.optimizer import PolicyOptimizer


class RecommendationPipeline:
    """
    Orchestrates recommendation policy generation.

    Resource resolution is performed by the metadata-driven
    ResourceResolver using ActionCatalog and BuilderRegistry.
    """

    def __init__(self) -> None:

        self._resource_resolver = ResourceResolver(
            catalog=ActionCatalog(),
            builders=create_registry(),
        )

        self._collector = ActionCollector()
        self._aggregator = ActionAggregator()
        self._metadata = MetadataResolver()
        self._compiler = StatementCompiler()

        self._builder = RecommendationBuilder()
        self._optimizer = PolicyOptimizer()
        self._resource_deduplicator = ResourceDeduplicator()

    # ------------------------------------------------------------------

    def build(
        self,
        permissions,
    ):

        #
        # Resolve observed resources.
        #
        self._resolve_resources(
            permissions
        )

        print(
            "\n================ RESOURCES ================="
        )

        for permission in permissions:

            if not permission.used:
                continue

            print(
                f"{permission.action:40}"
                f" Resources={len(permission.resources)}"
            )

            for resource in permission.resources:

                print(
                    f"   {resource.service:8}"
                    f"{resource.resource_type:20}"
                    f"{resource.arn}"
                )

        #
        # PermissionResult -> ActionEntry
        #
        actions = self._collector.collect(
            permissions
        )

        print(
            "\n================ ACTION COLLECTOR ================="
        )

        for action in actions:

            print(
                f"{action.action:40}"
                f" Resources={len(action.resources)}"
            )

        #
        # Enrich actions with IAM metadata.
        #
        actions = self._metadata.resolve(
            actions
        )

        print(
            "\n================ METADATA ================="
        )

        for action in actions:

            print(
                f"{action.action:45}"
                f" ResourceLevel={action.resource_level}"
                f" Resources={len(action.resources)}"
            )

        #
        # ActionEntry -> StatementGroup
        #
        statements = self._compiler.compile(
            actions
        )

        print(
            "\n================ STATEMENTS ================="
        )

        for statement in statements:

            print()

            print(
                "Wildcard:",
                statement.wildcard_only,
            )

            print(
                "Actions:",
                len(statement.actions),
            )

            print(
                "Resources:",
                len(statement.resources),
            )

            for resource in statement.resources:

                print(resource.arn)

        #
        # StatementGroup -> RecommendationPolicy
        #
        policy = self._builder.build(
            statements
        )

        print(
            "\n================ POLICY ================="
        )

        for statement in policy.statements:

            print()

            print(
                "Wildcard:",
                statement.wildcard_only,
            )

            print(
                "Actions:",
                len(statement.actions),
            )

            print(
                "Resources:",
                len(statement.resources),
            )

            for resource in statement.resources:

                print(resource.arn)

        #
        # Normalize policy.
        #
        return self._optimizer.optimize(
            policy
        )

    # ------------------------------------------------------------------

    def _resolve_resources(
        self,
        permissions,
    ) -> None:

        for permission in permissions:

            resources_by_arn = {}

            #
            # Resolve every observed CloudTrail event exactly once.
            #
            for event in getattr(
                permission,
                "events",
                [],
            ):

                resources = self._resource_resolver.resolve(
                    permission=event.permission,
                    document=event.raw,
                    region=event.aws_region,
                    account_id=event.account,
                )

                for resource in resources:

                    if not resource.arn:
                        continue

                    resources_by_arn.setdefault(
                        resource.arn,
                        resource,
                    )

            permission.resources = list(
                resources_by_arn.values()
            )

    # ------------------------------------------------------------------

    def deduplicate(
        self,
        actions,
    ):

        before = 0
        after = 0

        for action in actions:

            before += len(
                action.resources
            )

            unique = {}

            for resource in action.resources:

                unique.setdefault(
                    resource.arn,
                    resource,
                )

            action.resources = list(
                unique.values()
            )

            after += len(
                action.resources
            )

        print()
        print("=" * 70)
        print("RESOURCE DEDUPLICATION")
        print("=" * 70)
        print(f"Before : {before}")
        print(f"After  : {after}")
        print(f"Saved  : {before - after}")
        print()

        return actions
