from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor
from awspa.arn.builders.iam import role as build_role


class IAMRoleExtractor(BaseExtractor):
    """
    Extracts IAM Roles from CloudTrail events.
    """

    service = "iam"

    resource_type = "role"

    events = {
        "GetRole",
        "PassRole",
        "CreateRole",
        "DeleteRole",
        "UpdateRole",
        "UpdateAssumeRolePolicy",
        "AttachRolePolicy",
        "DetachRolePolicy",
        "PutRolePolicy",
        "DeleteRolePolicy",
        "TagRole",
        "UntagRole",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        params = event.request_parameters or {}

        role_name = params.get("roleName")

        if not role_name:
            return []

        arn = build_role(
            region=event.aws_region,
            account_id=event.account_id,
            identifier=role_name,
        )

        return [
            Resource(
                service=self.service,
                resource_type=self.resource_type,
                arn=arn,
            )
        ]
