from __future__ import annotations

from dataclasses import dataclass

from .models import StatementGroup


@dataclass(slots=True)
class StatementRelationship:
    """
    Represents a subset relationship between two statements.

    child.resources ⊂ parent.resources
    """

    parent: StatementGroup
    child: StatementGroup


class StatementRelationshipAnalyzer:
    """
    Finds subset relationships between StatementGroups.

    It does not modify the statements.

    Example:

        Statement A
            Resources:
                A
                B
                C

        Statement B
            Resources:
                A
                B

    Produces:

        StatementRelationship(
            parent=A,
            child=B,
        )
    """

    # ------------------------------------------------------------------

    def analyze(
        self,
        statements: list[StatementGroup],
    ) -> list[StatementRelationship]:

        relationships: list[
            StatementRelationship
        ] = []

        for parent in statements:

            #
            # Wildcard statements cannot participate.
            #
            if parent.wildcard_only:
                continue

            parent_resources = {
                resource.arn
                for resource in parent.resources
            }

            if not parent_resources:
                continue

            for child in statements:

                if parent is child:
                    continue

                if child.wildcard_only:
                    continue

                child_resources = {
                    resource.arn
                    for resource in child.resources
                }

                if not child_resources:
                    continue

                #
                # Child must be a strict subset.
                #
                if (
                    child_resources < parent_resources
                ):
                    relationships.append(
                        StatementRelationship(
                            parent=parent,
                            child=child,
                        )
                    )

        #
        # Larger parents first.
        #
        relationships.sort(
            key=lambda relation: (
                -len(relation.parent.resources),
                len(relation.child.resources),
            )
        )

        return relationships
