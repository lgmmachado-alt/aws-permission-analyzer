from __future__ import annotations

from .models import PolicySummary


class GovernanceAnalyzer:

    def analyze(
        self,
        results,
    ):

        policies = {}

        for result in results:

            for source in result.permission.sources:

                key = (
                    source.policy_name,
                    source.policy_type,
                )

                if key not in policies:

                    policies[key] = PolicySummary(

                        name=source.policy_name,

                        policy_type=source.policy_type,

                    )

                policy = policies[key]

                policy.granted += 1

                if result.used:

                    policy.used += 1

                policy.permissions.append(
                    result.permission.action
                )

        #
        # Estatísticas
        #
        for policy in policies.values():

            policy.unused = (
                policy.granted
                - policy.used
            )

            if policy.granted:

                policy.coverage = (
                    policy.used
                    / policy.granted
                    * 100
                )

        return sorted(

            policies.values(),

            key=lambda x: x.coverage,

        )
