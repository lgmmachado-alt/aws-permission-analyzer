"""
Resource Pattern Optimizer.

Compresses well-known IAM Role patterns into wildcard resources.

Example:

Before

arn:aws:iam::111111111111:role/AWSServiceRoleForBackup
arn:aws:iam::111111111111:role/AWSServiceRoleForConfig
arn:aws:iam::111111111111:role/AWSServiceRoleForCloudTrail

After

arn:aws:iam::111111111111:role/AWSServiceRoleFor*
"""

from __future__ import annotations

from copy import deepcopy

from ..base import Optimizer
from ..models import (
    OptimizationResult,
    OptimizationSuggestion,
)


class ResourcePatternOptimizer(Optimizer):

    name = "Resource Pattern Optimizer"

    priority = 25

    #
    # Only patterns already validated by AWS naming conventions.
    #
    PATTERNS = (
        "role/AWSServiceRoleFor",
        "role/AWSReservedSSO_",
        "role/StackSet-",
    )

    #
    # Minimum resources required before replacing by wildcard.
    #
    MIN_GROUP_SIZE = 4

    def optimize(
        self,
        policy: dict,
    ) -> OptimizationResult:

        document = deepcopy(policy)

        statements = document.get("Statement", [])

        before = 0
        after = 0

        changed = False

        for statement in statements:

            resources = statement.get("Resource")

            if not isinstance(resources, list):
                continue

            before += len(resources)

            optimized = self._optimize_resources(resources)

            after += len(optimized)

            if optimized != resources:
                changed = True
                statement["Resource"] = optimized

        result = OptimizationResult(policy=document)

        if changed:

            result.changed = True

            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Compressed IAM resource patterns",
                    description=(
                        f"Reduced resources "
                        f"from {before} to {after}."
                    ),
                    before=before,
                    after=after,
                )
            )

        return result

    def _optimize_resources(
        self,
        resources: list[str],
    ) -> list[str]:

        remaining = list(resources)

        optimized: list[str] = []

        for pattern in self.PATTERNS:

            groups = {}

            for arn in list(remaining):

                marker = pattern

                index = arn.find(marker)

                if index == -1:
                    continue

                prefix = arn[: index + len(marker)]

                groups.setdefault(prefix, []).append(arn)

            for prefix, matches in groups.items():

                if len(matches) < self.MIN_GROUP_SIZE:
                    continue

                optimized.append(prefix + "*")

                for arn in matches:
                    remaining.remove(arn)

        optimized.extend(remaining)

        #
        # Remove duplicates while preserving order.
        #
        return list(dict.fromkeys(sorted(optimized)))
