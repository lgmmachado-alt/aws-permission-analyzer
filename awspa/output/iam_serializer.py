from __future__ import annotations

from awspa.core.policy import Policy


class IAMSerializer:
    """
    Serializes a Policy into an AWS IAM Policy document.
    """

    def serialize(
        self,
        policy: Policy,
    ) -> dict:

        statements = []

        ordered = sorted(
            policy.statements,
            key=lambda statement: (
                statement.effect,
                tuple(statement.actions),
                tuple(statement.resources),
            ),
        )

        for index, statement in enumerate(
            ordered,
            start=1,
        ):

            if not statement.actions:
                continue

            if not statement.resources:
                resource = "*"
            elif len(statement.resources) == 1:
                resource = statement.resources[0]
            else:
                resource = statement.resources

            statements.append(
                {
                    "Sid": f"Statement{index:04d}",
                    "Effect": statement.effect,
                    "Action": (
                        statement.actions[0]
                        if len(statement.actions) == 1
                        else statement.actions
                    ),
                    "Resource": resource,
                }
            )

        return {
            "Version": policy.version,
            "Statement": statements,
        }
