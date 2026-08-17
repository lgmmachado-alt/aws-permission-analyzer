from awspa.iam.generator.catalog.evidence_catalog import (
    EvidenceCatalog,
)
from awspa.iam.generator.catalog.evidence_mapper import (
    PathEvidence,
)
from awspa.iam.generator.catalog.path_resolver import (
    PathResolver,
)


INSTANCE_PATH = (
    "requestParameters.instancesSet.items[].instanceId"
)


def build_catalog() -> EvidenceCatalog:

    catalog = EvidenceCatalog()

    catalog.add(
        PathEvidence(
            service="ec2",
            action="DescribeInstances",
            resource_type="instance",
            path=INSTANCE_PATH,
            occurrences=1,
        )
    )

    return catalog


def test_evidence_is_used_when_no_explicit_mapping():

    resolver = PathResolver(
        evidence_catalog=build_catalog()
    )

    paths = resolver.resolve(
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
    )

    assert paths == [
        INSTANCE_PATH
    ]


def test_explicit_mapping_has_priority_over_evidence():

    catalog = EvidenceCatalog()

    catalog.add(
        PathEvidence(
            service="ec2",
            action="DescribeImages",
            resource_type="image",
            path="resources[].ARN",
            occurrences=1,
        )
    )

    resolver = PathResolver(
        evidence_catalog=catalog
    )

    paths = resolver.resolve(
        service="ec2",
        action="DescribeImages",
        resource_type="image",
    )

    assert paths == [
        "requestParameters.imagesSet.items[].imageId"
    ]


def test_common_mapping_is_used_without_evidence():

    resolver = PathResolver()

    paths = resolver.resolve(
        service="iam",
        action="CreateRole",
        resource_type="role",
    )

    assert paths == [
        "requestParameters.roleName"
    ]


def test_auto_mapping_is_used_without_evidence():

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
