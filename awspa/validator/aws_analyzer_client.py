from __future__ import annotations

import json
from typing import Any

import boto3
from botocore.client import BaseClient
from botocore.exceptions import BotoCoreError, ClientError

from .exceptions import AWSValidationError


class AWSAnalyzerClient:
    """
    Wrapper around the AWS IAM Access Analyzer API.

    This class is responsible only for communicating with AWS.
    It does not perform conversions or business logic.
    """

    def __init__(
        self,
        session: boto3.Session,
    ) -> None:

        self._client: BaseClient = session.client(
            "accessanalyzer"
        )

    def validate_policy(
        self,
        policy: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Validate an IAM policy using AWS Access Analyzer.
        """

        try:

            return self._client.validate_policy(
                policyDocument=json.dumps(policy),
                policyType="IDENTITY_POLICY",
            )

        except (ClientError, BotoCoreError) as ex:

            raise AWSValidationError(
                f"Unable to validate IAM policy: {ex}"
            ) from ex
