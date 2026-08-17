from awspa.arn.builders.bootstrap import create_registry
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


def create_resolver() -> ResourceResolver:

    return ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )


def build_event(
    *,
    event_name: str,
) -> CloudTrailEvent:

    return CloudTrailEvent(
        event_id="1",
        event_time="2026-01-01T00:00:00Z",
        event_source="ec2.amazonaws.com",
        event_name=event_name,
        aws_region="sa-east-1",
        account_id="123456789012",
        response_elements={
            "instancesSet": {
                "items": [
                    {
                        "instanceId": "i-123",
                    }
                ]
            }
        },
    )


def test_supported_event():

    resolver = create_resolver()

    event = build_event(
        event_name="RunInstances",
    )

    resources = resolver.resolve(
        permission=event.permission,
        document={
            "responseElements": event.response_elements,
        },
        region=event.aws_region,
        account_id=event.account_id,
    )

    assert len(resources) == 1

    assert resources[0].resource_type == "instance"

    assert resources[0].resource_id == "i-123"

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:"
        "instance/i-123"
    )


def test_unsupported_event():

    resolver = create_resolver()

    event = build_event(
        event_name="TerminateInstances",
    )

    resources = resolver.resolve(
        permission=event.permission,
        document={
            "responseElements": event.response_elements,
        },
        region=event.aws_region,
        account_id=event.account_id,
    )

    assert resources == []
