from awspa.core.policy import Policy


class PolicyReport:

    def summary(
        self,
        policy: Policy,
    ) -> dict:

        return {
            "version": policy.version,
            "statements": len(policy.statements),
        }
