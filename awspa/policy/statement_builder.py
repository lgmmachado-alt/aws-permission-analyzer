from collections.abc import Iterable

from awspa.core.statement import Statement
from awspa.policy.statement_aggregator import StatementGroup


class StatementBuilder:
    """
    Builds IAM Statements from aggregated statement groups.
    """

    def build(
        self,
        groups: Iterable[StatementGroup],
    ) -> list[Statement]:

        statements: list[Statement] = []

        for group in groups:

            resources = sorted(group.resources)

            #
            # Resource="*" must be emitted as a wildcard statement.
            #

            if resources == ["*"]:
                resources = ["*"]

            statements.append(
                Statement(
                    actions=sorted(group.actions),
                    resources=resources,
                )
            )

        return statements
