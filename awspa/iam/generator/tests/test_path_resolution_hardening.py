from __future__ import annotations

from awspa.iam.generator.catalog.path_resolver import PathResolver


def test_explicit_path_has_highest_priority():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="ec2",
        action="DescribeImages",
        resource_type="image",
    )

    assert paths == [
        "requestParameters.imagesSet.items[].imageId"
    ]


def test_explicit_instance_path_is_used():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
    )

    assert paths == [
        "requestParameters.instancesSet.items[].instanceId"
    ]


def test_explicit_volume_path_is_used():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="ec2",
        action="DescribeVolumes",
        resource_type="volume",
    )

    assert paths == [
        "requestParameters.volumeSet.items[].volumeId"
    ]


def test_common_path_is_used_before_auto():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="iam",
        action="CreateRole",
        resource_type="role",
    )

    assert paths == [
        "requestParameters.roleName"
    ]


def test_auto_path_is_used_as_fallback():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="ssm",
        action="UnknownAction",
        resource_type="parameter",
    )

    assert paths == [
        "requestParameters.name",
        "requestParameters.parameter",
        "requestParameters.parameterName",
        "resources[].ARN",
    ]


def test_unknown_resource_returns_empty():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="ec2",
        action="UnknownAction",
        resource_type="unknown",
    )

    assert paths == []


def test_unknown_ec2_resource_does_not_get_inferred_path():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="ec2",
        action="RunInstances",
        resource_type="security-group",
    )

    assert paths == []
