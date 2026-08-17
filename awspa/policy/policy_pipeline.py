import json
from dataclasses import asdict

from awspa.core.policy import Policy


class PolicyWriter:

    def write(
        self,
        policy: Policy,
    ) -> str:

        document = {
            "Version": policy.version,
            "Statement": [
                {
                    "Effect": statement.effect,
                    "Action": sorted(statement.actions),
                    "Resource": sorted(statement.resources),
                    **(
                        {"Condition": statement.conditions}
                        if statement.conditions
                        else {}
                    ),
                }
                for statement in policy.statements
            ],
        }

        return json.dumps(
            document,
            indent=4,
            sort_keys=True,
        )
