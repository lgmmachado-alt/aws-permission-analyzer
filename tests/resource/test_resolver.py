from awspa.arn.builders.bootstrap import create_registry
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


def build_event(
    *,
    event_name: str = "RunInstances",
    request_parameters: dict | None = None,
    response_elements: dict | None = None,
) -> CloudTrailEvent:

    return CloudTrailEvent(
        event_id="1",
        event_time="2026-01-01T00:00:00Z",
        event_source="ec2.amazonaws.com",
        event_name=event_name,
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters=request_parameters or {},
        response_elements=response_elements or {},
    )


def create_resolver() -> ResourceResolver:

    return ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )


def test_resolve_resources():

    resolver = create_resolver()

    event = build_event(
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

    resources = resolver.resolve(
        permission="ec2:RunInstances",
        document={
            "requestParameters": event.request_parameters,
            "responseElements": event.response_elements,
        },
        region=event.aws_region,
        account_id=event.account_id,
    )

    assert len(resources) == 1

    assert resources[0].service == "ec2"

    assert resources[0].resource_type == "instance"

    assert resources[0].resource_id == "i-123"

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:"
        "instance/i-123"
    )


def test_unknown_service():

    resolver = create_resolver()

    resources = resolver.resolve(
        permission="unknown:Test",
        document={},
        region="sa-east-1",
        account_id="123456789012",
    )

    assert resources == []
