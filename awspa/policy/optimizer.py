from awspa.core.policy import Policy
from awspa.core.statement import Statement


class PolicyOptimizer:
    """
    Performs safe policy optimizations.
    """

    def optimize(
        self,
        policy: Policy,
    ) -> Policy:

        unique: dict[
            tuple[tuple[str, ...], tuple[str, ...]],
            Statement,
        ] = {}

        for statement in policy.statements:

            key = (
                tuple(sorted(statement.actions)),
                tuple(sorted(statement.resources)),
            )

            unique[key] = statement

        return Policy(
            statements=list(unique.values()),
        )
