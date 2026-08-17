from __future__ import annotations

import json
from pathlib import Path

from awspa.arn.builders.bootstrap import create_registry
from awspa.cloudtrail.parser import CloudTrailParser
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


DATA_DIR = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "cloudtrail"
)


def load_event(filename: str):

    with (DATA_DIR / filename).open(
        "r",
        encoding="utf-8",
    ) as fp:

        record = json.load(fp)

    return CloudTrailParser.parse_record(record)


def resolve_event(
    resolver: ResourceResolver,
    event,
):

    return resolver.resolve(
        permission=event.permission,
        document=event.raw,
        region=event.aws_region,
        account_id=event.account_id,
    )


def build_resolver() -> ResourceResolver:

    return ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )


def test_describe_images():

    event = load_event(
        "ec2_DescribeImages.json"
    )

    assert event is not None

    resolver = build_resolver()

    resources = resolve_event(
        resolver,
        event,
    )

    assert len(resources) == 1

    resource = resources[0]

    assert resource.service == "ec2"

    assert resource.resource_type == "image"

    assert (
        resource.resource_id
        == "ami-0123456789abcdef0"
    )


def test_describe_instance_status():

    event = load_event(
        "ec2_DescribeInstanceStatus.json"
    )

    assert event is not None

    resolver = build_resolver()

    resources = resolve_event(
        resolver,
        event,
    )

    assert len(resources) == 1

    resource = resources[0]

    assert resource.service == "ec2"

    assert resource.resource_type == "instance"

    assert resource.resource_id.startswith(
        "i-"
    )


def test_describe_addresses():

    event = load_event(
        "ec2_DescribeAddresses.json"
    )

    assert event is not None

    resolver = build_resolver()

    resources = resolve_event(
        resolver,
        event,
    )

    assert len(resources) == 1

    resource = resources[0]

    assert resource.service == "ec2"

    assert resource.resource_type == "elastic-ip"

    assert (
        resource.resource_id
        == "192.0.2.10"
    )
