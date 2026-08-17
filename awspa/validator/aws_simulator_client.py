"""
AWS Permission Analyzer

IAM Policy Simulator client.

Single responsibility:
    Execute SimulateCustomPolicy requests.
"""

from __future__ import annotations

import json
import time
from typing import Any

import boto3
from botocore.exceptions import ClientError


class AwsSimulatorClient:
    """
    Wrapper around IAM SimulateCustomPolicy.

    Handles retries and throttling automatically.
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
        actions: list[str],
        resources: list[str],
        context_entries: list[dict[str, Any]] | None = None,
    ) -> list[dict[str, Any]]:
        """
        Execute SimulateCustomPolicy.

        Returns AWS EvaluationResults.
        """

        document = json.dumps(
            policy,
            separators=(",", ":"),
        )

        retries = 0

        while True:

            try:

                paginator = self._client.get_paginator(
                    "simulate_custom_policy",
                )

                results: list[dict[str, Any]] = []

                pages = paginator.paginate(
                    PolicyInputList=[
                        document,
                    ],
                    ActionNames=actions,
                    ResourceArns=resources,
                    ContextEntries=context_entries or [],
                )

                for page in pages:

                    results.extend(
                        page.get(
                            "EvaluationResults",
                            [],
                        )
                    )

                return results

            except ClientError as exc:

                code = exc.response["Error"]["Code"]

                #
                # Retry on throttling.
                #
                if (
                    code in (
                        "Throttling",
                        "ThrottlingException",
                        "TooManyRequestsException",
                    )
                    and retries < self.MAX_RETRIES
                ):

                    retries += 1

                    time.sleep(
                        2**retries
                    )

                    continue

                raise
