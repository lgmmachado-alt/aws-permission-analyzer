from awspa.iam.generator.catalog.path_resolver import PathResolver


def test_explicit_path_has_priority():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="ec2",
        action="DescribeImages",
        resource_type="image",
    )

    assert paths == [
        "requestParameters.imagesSet.items[].imageId"
    ]


def test_common_path_is_used():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="iam",
        action="CreateRole",
        resource_type="role",
    )

    assert paths == [
        "requestParameters.roleName"
    ]


def test_auto_path_is_used(monkeypatch):

    from awspa.iam.generator.catalog import path_resolver

    monkeypatch.setitem(
        path_resolver.AUTO_PATHS,
        "test-resource",
        [
            "requestParameters.testId",
            "resources[].ARN",
        ],
    )

    resolver = PathResolver()

    paths = resolver.resolve(
        service="test",
        action="UnknownAction",
        resource_type="test-resource",
    )

    assert paths == [
        "requestParameters.testId",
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
