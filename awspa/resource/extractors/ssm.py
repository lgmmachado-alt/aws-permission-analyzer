"""
AWS Permission Analyzer

AWS Systems Manager Resource Extractor
"""

from __future__ import annotations

from awspa.models import (
    CloudTrailEvent,
    ResourceReference,
)

from awspa.resource.arn_builder import ArnBuilder
from awspa.resource.extractors.base import BaseExtractor
from awspa.resource.json_utils import JsonUtils


class SSMExtractor(BaseExtractor):
    """
    Extracts AWS Systems Manager Parameters from CloudTrail events.
    """

    service = "ssm"

    # =========================================================

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:

        raw = self.raw(event)

        resources: list[ResourceReference] = []

        #
        # ------------------------------------------------------
        # Single parameter
        # ------------------------------------------------------
        #

        parameter = JsonUtils.get(
            raw,
            "requestParameters.name",
            "requestParameters.parameterName",
        )

        if parameter:

            resources.append(
                ResourceReference(
                    arn=ArnBuilder.ssm_parameter(
                        self.account(event),
                        self.region(event),
                        parameter,
                    ),
                    service="ssm",
                    resource_type="parameter",
                    resource_id=parameter,
                    account=self.account(event),
                    region=self.region(event),
                )
            )

        #
        # ------------------------------------------------------
        # Multiple parameters
        # ------------------------------------------------------
        #

        names = JsonUtils.get(
            raw,
            "requestParameters.names",
        )

        if isinstance(names, list):

            for parameter in names:

                resources.append(
                    ResourceReference(
                        arn=ArnBuilder.ssm_parameter(
                            self.account(event),
                            self.region(event),
                            parameter,
                        ),
                        service="ssm",
                        resource_type="parameter",
                        resource_id=parameter,
                        account=self.account(event),
                        region=self.region(event),
                    )
                )

        #
        # ------------------------------------------------------
        # CloudTrail already returned the ARN
        # ------------------------------------------------------
        #

        arn = JsonUtils.get(
            raw,
            "resources[0].ARN",
        )

        if isinstance(arn, str) and arn.startswith("arn:"):

            resources.append(
                ResourceReference(
                    arn=arn,
                    service="ssm",
                    resource_type="parameter",
                    resource_id=arn.split("parameter/")[-1],
                    account=self.account(event),
                    region=self.region(event),
                )
            )

        return self.unique(resources)
