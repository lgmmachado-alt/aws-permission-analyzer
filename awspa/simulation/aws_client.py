"""
AWS Permission Analyzer

AWS IAM Policy Simulator client.
"""

from __future__ import annotations

import json
import time
from typing import Any

import boto3
from botocore.exceptions import ClientError

from .models import (
    SimulationDecision,
    SimulationRequest,
    SimulationResult,
)


class AwsSimulationClient:
    """
    Wrapper around IAM SimulateCustomPolicy.

    Converts AWS responses into domain models.
    """

    MAX_RETRIES = 5

    def __init__(
        self,
        session: boto3.Session,
    ) -> None:

        self._client = session.client("iam")

    # ------------------------------------------------------------------

    def simulate(
        self,
        *,
        policy: dict[str, Any],
        requests: list[SimulationRequest],
    ) -> list[SimulationResult]:

        print("=" * 70)
        print("AwsSimulationClient.simulate()")
        print(f"Simulation requests : {len(requests)}")
        print("=" * 70)

        if not requests:
            print("No simulation requests.")
            return []

        document = json.dumps(
            policy,
            separators=(",", ":"),
        )

        #
        # Agrupa por Action para reduzir chamadas à AWS
        #
        grouped: dict[str, list[str]] = {}

        for request in requests:

            grouped.setdefault(
                request.action,
                [],
            ).append(
                request.resource_arn,
            )

        print(f"Unique actions : {len(grouped)}")

        results: list[SimulationResult] = []

        for action, resources in grouped.items():

            print(
                f"Simulating {action} "
                f"({len(resources)} resources)"
            )

            results.extend(
                self._simulate_action(
                    document=document,
                    action=action,
                    resources=resources,
                )
            )

        print(
            f"Simulation finished. "
            f"Results: {len(results)}"
        )

        return results

    # ------------------------------------------------------------------

    def _simulate_action(
        self,
        *,
        document: str,
        action: str,
        resources: list[str],
    ) -> list[SimulationResult]:

        retries = 0

        while True:

            try:

                paginator = self._client.get_paginator(
                    "simulate_custom_policy",
                )

                pages = paginator.paginate(
                    PolicyInputList=[
                        document,
                    ],
                    ActionNames=[
                        action,
                    ],
                    ResourceArns=resources,
                )

                results: list[SimulationResult] = []

                for page in pages:

                    for evaluation in page.get(
                        "EvaluationResults",
                        [],
                    ):

                        results.append(
                            self._convert(
                                evaluation,
                            )
                        )

                return results

            except ClientError as exc:

                code = exc.response["Error"]["Code"]

                print(f"AWS Error: {code}")

                if (
                    code
                    in (
                        "Throttling",
                        "ThrottlingException",
                        "TooManyRequestsException",
                    )
                    and retries < self.MAX_RETRIES
                ):

                    retries += 1

                    print(
                        f"Retry {retries}/{self.MAX_RETRIES}"
                    )

                    time.sleep(2**retries)

                    continue

                raise

    # ------------------------------------------------------------------

    @staticmethod
    def _convert(
        evaluation: dict[str, Any],
    ) -> SimulationResult:

        decision = SimulationDecision(
            evaluation.get(
                "EvalDecision",
                "unknown",
            )
        )

        matched = tuple(
            statement.get(
                "SourcePolicyId",
                "",
            )
            for statement in evaluation.get(
                "MatchedStatements",
                [],
            )
        )

        missing = tuple(
            evaluation.get(
                "MissingContextValues",
                [],
            )
        )

        return SimulationResult(
            action=evaluation.get(
                "EvalActionName",
                "",
            ),
            resource_arn=evaluation.get(
                "EvalResourceName",
                "",
            ),
            decision=decision,
            matched_statements=matched,
            missing_context=missing,
        )
