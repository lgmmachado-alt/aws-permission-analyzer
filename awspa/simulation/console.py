"""
AWS Permission Analyzer

Simulation console output.
"""

from __future__ import annotations

from .models import (
    SimulationDecision,
    SimulationSummary,
)


class SimulationConsole:
    """
    Prints the simulation results.
    """

    def print(
        self,
        summary: SimulationSummary,
    ) -> None:

        print()
        print("=" * 70)
        print("SIMULATION")
        print("=" * 70)

        stats = summary.statistics

        print(f"Requests............. {stats.total_requests}")
        print(f"Allowed.............. {stats.allowed}")
        print(f"Implicit Deny........ {stats.implicit_deny}")
        print(f"Explicit Deny........ {stats.explicit_deny}")
        print(f"Errors............... {stats.errors}")
        print(f"Confidence........... {stats.confidence:.2f}%")

        self._print_results(
            summary,
            SimulationDecision.IMPLICIT_DENY,
            "IMPLICIT DENY",
        )

        self._print_results(
            summary,
            SimulationDecision.EXPLICIT_DENY,
            "EXPLICIT DENY",
        )

    # ------------------------------------------------------------------

    def _print_results(
        self,
        summary: SimulationSummary,
        decision: SimulationDecision,
        title: str,
    ) -> None:

        results = [
            result
            for result in summary.results
            if result.decision is decision
        ]

        if not results:
            return

        print()
        print("-" * 70)
        print(title)
        print("-" * 70)

        for result in results:

            print()
            print(f"Action............... {result.action}")
            print(f"Resource............. {result.resource_arn}")

            if result.matched_statements:

                print(
                    "Matched Statements... "
                    + ", ".join(result.matched_statements)
                )

            if result.missing_context:

                print(
                    "Missing Context...... "
                    + ", ".join(result.missing_context)
                )
