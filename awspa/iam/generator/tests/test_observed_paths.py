from awspa.iam.generator.catalog.path_resolver import PathResolver


def test_describe_images_path():

    resolver = PathResolver()

    assert resolver.resolve(
        service="ec2",
        action="DescribeImages",
        resource_type="image",
    ) == [
        "requestParameters.imagesSet.items[].imageId"
    ]


def test_describe_instance_status_path():

    resolver = PathResolver()

    assert resolver.resolve(
        service="ec2",
        action="DescribeInstanceStatus",
        resource_type="instance",
    ) == [
        "requestParameters.instancesSet.items[].instanceId"
    ]


def test_describe_addresses_path():

    resolver = PathResolver()

    assert resolver.resolve(
        service="ec2",
        action="DescribeAddresses",
        resource_type="elastic-ip",
    ) == [
        "requestParameters.filterSet.items[].valueSet.items[].value"
    ]


def test_describe_instances_path():

    resolver = PathResolver()

    assert resolver.resolve(
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
    ) == [
        "requestParameters.instancesSet.items[].instanceId"
    ]


def test_describe_volumes_path():

    resolver = PathResolver()

    assert resolver.resolve(
        service="ec2",
        action="DescribeVolumes",
        resource_type="volume",
    ) == [
        "requestParameters.volumeSet.items[].volumeId"
    ]
