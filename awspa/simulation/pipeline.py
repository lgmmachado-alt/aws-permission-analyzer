"""
AWS Permission Analyzer

Simulation pipeline.
"""

from __future__ import annotations

from .models import (
    SimulationRequest,
    SimulationSummary,
)
from .simulator import Simulator


class SimulationPipeline:
    """
    Executes the complete simulation pipeline.

    Responsibilities

        • Execute simulation

        • Return aggregated summary
    """

    def __init__(
        self,
        simulator: Simulator,
    ) -> None:

        self._simulator = simulator

    # ------------------------------------------------------------------

    def run(
        self,
        *,
        policy: dict,
        requests: list[SimulationRequest],
    ) -> SimulationSummary:

        return self._simulator.simulate(
            policy=policy,
            requests=requests,
        )
        print("SimulationPipeline.run()")
