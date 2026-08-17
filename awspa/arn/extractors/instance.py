"""
AWS Permission Analyzer

EC2 Instance ARN Extractor.
"""

from __future__ import annotations

from awspa.cloudtrail.event import CloudTrailEvent

from ..builders.ec2 import EC2Arn
from ..extractor import ArnExtractor
from ..models import ExtractedResource
from ..path_extractor import PathExtractor


class EC2InstanceExtractor(ArnExtractor):
    """
    Extract EC2 Instance ARNs from CloudTrail events.
    """

    resource_type = "instance"

    # ------------------------------------------------------------------

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ExtractedResource]:

        instance_ids = []

        #
        # RunInstances
        #
        instance_ids.extend(
            PathExtractor.extract(
                event.raw_event,
                "responseElements.instancesSet.items[].instanceId",
            )
        )

        #
        # StartInstances
        # StopInstances
        # TerminateInstances
        #
        instance_ids.extend(
            PathExtractor.extract(
                event.raw_event,
                "requestParameters.instancesSet.items[].instanceId",
            )
        )

        #
        # ModifyInstanceAttribute
        #
        instance_ids.extend(
            PathExtractor.extract(
                event.raw_event,
                "requestParameters.instanceId",
            )
        )

        resources = []

        for instance_id in dict.fromkeys(instance_ids):

            arn = EC2Arn.instance(
                account=event.account_id,
                region=event.region,
                instance_id=instance_id,
            )

            resources.append(
                ExtractedResource(
                    resource_type=self.resource_type,
                    identifier=instance_id,
                    arn=arn,
                )
            )

        return self.unique(resources)
