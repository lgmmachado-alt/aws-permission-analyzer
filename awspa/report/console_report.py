from __future__ import annotations


class ConsoleReport:

    WIDTH = 70

    # ---------------------------------------------------------

    def _separator(self):

        print("=" * self.WIDTH)

    # ---------------------------------------------------------

    def _title(
        self,
        title: str,
    ):

        print()
        self._separator()
        print(title)
        self._separator()

    # ---------------------------------------------------------

    def print_findings(
        self,
        findings,
    ):

        self._title("FINDINGS")

        if not findings.findings:

            print("No findings.")
            return

        for finding in findings.findings:

            print(f"[{finding.severity}] {finding.title}")
            print(f"Category      : {finding.category}")
            print(f"Description   : {finding.description}")
            print(f"Recommendation: {finding.recommendation}")
            print()

    # ---------------------------------------------------------

    def print_least_privilege(
        self,
        recommendation,
        results,
        filename,
    ):

        self._title("LEAST PRIVILEGE")

        granted = len(results)

        used = sum(
            1
            for result in results
            if result.used
        )

        unused = granted - used

        generated = len(
            recommendation.statements
        )

        #
        # RecommendationStatement V3
        # actions: list[str]
        #
        services = len(
            {
                action.split(":")[0]
                for statement in recommendation.statements
                for action in statement.actions
            }
        )

        reduction = (
            ((granted - generated) / granted) * 100
            if granted else 0.0
        )

        print(f"Granted   : {granted}")
        print(f"Used      : {used}")
        print(f"Unused    : {unused}")
        print(f"Generated : {generated}")
        print(f"Services  : {services}")
        print(f"Reduction : {reduction:.2f}%")

        print(f"Policy    : {filename}")

        if used == 0:

            print()
            print(
                "No granted permissions were observed "
                "during the selected CloudTrail period."
            )

            print(
                "The generated policy is intentionally empty."
            )

    # ---------------------------------------------------------

    def print_used_permissions(
        self,
        results,
    ):

        self._title("USED PERMISSIONS")

        found = False

        for result in results:

            if not result.used:
                continue

            found = True

            print(
                result.action,
                result.event_count,
                result.last_used,
            )

        if not found:

            print("No permissions were used.")

    # ---------------------------------------------------------

    def print_governance(
        self,
        policies,
    ):

        self._title("IAM POLICIES")

        if not policies:

            print("No IAM policies.")
            return

        for policy in policies:

            print()

            print(policy.name)

            print(f"Type      : {policy.policy_type}")
            print(f"Granted   : {policy.granted}")
            print(f"Used      : {policy.used}")
            print(f"Unused    : {policy.unused}")
            print(f"Coverage  : {policy.coverage:.1f}%")

    # ---------------------------------------------------------

    def print_results(
        self,
        engine,
        results,
    ):

        engine.print(results)
