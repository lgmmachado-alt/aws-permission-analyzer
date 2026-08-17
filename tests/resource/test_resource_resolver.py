from __future__ import annotations

import pytest

from awspa.arn.builders.bootstrap import create_registry
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


@pytest.fixture
def resolver() -> ResourceResolver:

    return ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )


def build_event(
    *,
    permission: str,
    request_parameters: dict | None = None,
    response_elements: dict | None = None,
) -> tuple[str, dict, str, str]:

    event = CloudTrailEvent(
        event_id="event-123456",
        event_time="2025-01-01T00:00:00Z",
        event_source="ec2.amazonaws.com",
        event_name=permission.split(":")[1],
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters=request_parameters or {},
        response_elements=response_elements or {},
    )

    document = {
        "requestParameters": event.request_parameters,
        "responseElements": event.response_elements,
    }

    return (
        permission,
        document,
        event.aws_region,
        event.account_id,
    )


def test_run_instances_instance(resolver):

    permission, document, region, account = build_event(
        permission="ec2:RunInstances",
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

    resources = resolver.resolve(
        permission=permission,
        document=document,
        region=region,
        account_id=account,
    )

    assert len(resources) == 1

    resource = resources[0]

    assert resource.resource_type == "instance"

    assert (
        resource.arn
        == "arn:aws:ec2:sa-east-1:123456789012:"
        "instance/i-0123456789abcdef0"
    )


def test_start_instances(resolver):

    permission, document, region, account = build_event(
        permission="ec2:StartInstances",
        request_parameters={
            "instancesSet": {
                "items": [
                    {
                        "instanceId": "i-aaaaaaaa",
                    }
                ]
            }
        },
    )

    resources = resolver.resolve(
        permission=permission,
        document=document,
        region=region,
        account_id=account,
    )

    assert len(resources) == 1

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:"
        "instance/i-aaaaaaaa"
    )


def test_duplicate_resources_removed(resolver):

    permission, document, region, account = build_event(
        permission="ec2:StartInstances",
        request_parameters={
            "instancesSet": {
                "items": [
                    {
                        "instanceId": "i-11111111",
                    },
                    {
                        "instanceId": "i-11111111",
                    },
                ]
            }
        },
    )

    resources = resolver.resolve(
        permission=permission,
        document=document,
        region=region,
        account_id=account,
    )

    assert len(resources) == 1


def test_unknown_permission_returns_empty(resolver):

    resources = resolver.resolve(
        permission="unknown:Anything",
        document={},
        region="sa-east-1",
        account_id="123456789012",
    )

    assert resources == []


def test_builder_not_registered(resolver):

    catalog = resolver._catalog

    action = catalog.get("ec2:RunInstances")

    resource_type = next(
        resource
        for resource in action.resource_types
        if resource.builder == "ec2.instance"
    )

    original = resource_type.builder

    resource_type.builder = "ec2.unknown"

    try:

        permission, document, region, account = build_event(
            permission="ec2:RunInstances",
            response_elements={
                "instancesSet": {
                    "items": [
                        {
                            "instanceId": "i-12345678",
                        }
                    ]
                }
            },
        )

        resources = resolver.resolve(
            permission=permission,
            document=document,
            region=region,
            account_id=account,
        )

        assert resources == []

    finally:

        resource_type.builder = original
