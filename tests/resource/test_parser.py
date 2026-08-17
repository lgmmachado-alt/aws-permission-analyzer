from awspa.arn.builders.bootstrap import create_registry
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


def build_event(
    *,
    event_source: str,
    event_name: str,
    request_parameters: dict | None = None,
    response_elements: dict | None = None,
) -> CloudTrailEvent:

    return CloudTrailEvent(
        event_id="event-123456",
        event_time="2025-01-01T00:00:00Z",
        event_source=event_source,
        event_name=event_name,
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters=request_parameters or {},
        response_elements=response_elements or {},
    )


def resolver() -> ResourceResolver:

    return ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )


def resolve_event(
    event: CloudTrailEvent,
):

    document = {
        "requestParameters": event.request_parameters,
        "responseElements": event.response_elements,
        "resources": event.raw_event.get(
            "resources",
            [],
        ),
    }

    return resolver().resolve(
        permission=event.permission,
        document=document,
        region=event.aws_region,
        account_id=event.account_id,
    )


def test_resolve_instance():

    event = build_event(
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        response_elements={
            "instancesSet": {
                "items": [
                    {
                        "instanceId": "i-0123456789abcdef0",
                    }
                ]
            }
        },
    )

    resources = resolve_event(event)

    assert len(resources) == 1

    resource = resources[0]

    assert resource.service == "ec2"
    assert resource.resource_type == "instance"

    assert (
        resource.arn
        == "arn:aws:ec2:sa-east-1:123456789012:"
        "instance/i-0123456789abcdef0"
    )


def test_unresolved_subnet_without_catalog_path():

    event = build_event(
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        request_parameters={
            "subnetId": "subnet-12345678"
        },
    )

    resources = resolve_event(event)

    assert resources == []


def test_unresolved_security_group_without_catalog_path():

    event = build_event(
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        request_parameters={
            "groupSet": {
                "items": [
                    {
                        "groupId": "sg-11111111",
                    },
                    {
                        "groupId": "sg-22222222",
                    },
                ]
            }
        },
    )

    resources = resolve_event(event)

    assert resources == []


def test_unknown_service_returns_empty_list():

    event = build_event(
        event_source="unknown.amazonaws.com",
        event_name="Anything",
        request_parameters={},
    )

    resources = resolve_event(event)

    assert resources == []
