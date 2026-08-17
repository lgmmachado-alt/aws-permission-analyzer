from awspa.arn.builders.bootstrap import create_registry
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


def test_ec2_pipeline():

    # Arrange
    resolver = ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )

    event = CloudTrailEvent(
        event_id="1",
        event_time="2026-01-01T00:00:00Z",
        event_source="ec2.amazonaws.com",
        event_name="StartInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={
            "instancesSet": {
                "items": [
                    {
                        "instanceId": "i-0123456789abcdef0"
                    }
                ]
            }
        },
    )

    # Act
    resources = resolver.resolve(
        permission="ec2:StartInstances",
        document={
            "requestParameters": event.request_parameters,
        },
        region=event.aws_region,
        account_id=event.account_id,
    )

    # Assert
    assert len(resources) == 1

    resource = resources[0]

    assert resource.service == "ec2"

    assert resource.resource_type == "instance"

    assert resource.resource_id == "i-0123456789abcdef0"

    assert (
        resource.arn
        == "arn:aws:ec2:sa-east-1:123456789012:"
        "instance/i-0123456789abcdef0"
    )
