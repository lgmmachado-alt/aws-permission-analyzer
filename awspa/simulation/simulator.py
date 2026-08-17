"""
AWS Permission Analyzer

Simulation service.
"""

from __future__ import annotations

from collections import OrderedDict

from .aws_client import AwsSimulationClient
from .models import (
    SimulationRequest,
    SimulationResult,
    SimulationSummary,
)


class Simulator:
    """
    Executes IAM Policy Simulator requests.

    Responsibilities

        • Remove duplicated requests

        • Execute AWS simulations

        • Aggregate results
    """

    def __init__(
        self,
        client: AwsSimulationClient,
    ) -> None:

        self._client = client

    # ------------------------------------------------------------------

    def simulate(
        self,
        *,
        policy: dict,
        requests: list[SimulationRequest],
    ) -> SimulationSummary:

        summary = SimulationSummary()

        unique_requests = self._unique(
            requests
        )

        results = self._client.simulate(
            policy=policy,
            requests=unique_requests,
        )

        for result in results:

            summary.add(
                result
            )

        return summary

        print("Simulator.simulate()")

    # ------------------------------------------------------------------

    @staticmethod
    def _unique(
        requests: list[SimulationRequest],
    ) -> list[SimulationRequest]:

        unique: OrderedDict[
            tuple[str, str],
            SimulationRequest,
        ] = OrderedDict()

        for request in requests:

            key = (
                request.action,
                request.resource_arn,
            )

            unique[key] = request

        return list(
            unique.values()
        )
