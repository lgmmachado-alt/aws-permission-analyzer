from awspa.iam.generator.catalog.evidence_catalog import (
    EvidenceCatalog,
)
from awspa.iam.generator.catalog.evidence_mapper import (
    PathEvidence,
)


def build_evidence(
    path: str,
    occurrences: int = 1,
) -> PathEvidence:

    return PathEvidence(
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
        path=path,
        occurrences=occurrences,
    )


def test_add_and_get():

    catalog = EvidenceCatalog()

    evidence = build_evidence(
        "requestParameters.instancesSet.items[].instanceId",
        occurrences=2,
    )

    catalog.add(evidence)

    result = catalog.get(
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
    )

    assert result == [evidence]


def test_paths_returns_only_paths():

    catalog = EvidenceCatalog()

    catalog.add(
        build_evidence(
            "requestParameters.instancesSet.items[].instanceId"
        )
    )

    assert catalog.paths(
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
    ) == [
        "requestParameters.instancesSet.items[].instanceId"
    ]


def test_unknown_evidence_returns_empty():

    catalog = EvidenceCatalog()

    assert catalog.get(
        service="ec2",
        action="DescribeVolumes",
        resource_type="volume",
    ) == []


def test_duplicate_evidence_is_not_added_twice():

    catalog = EvidenceCatalog()

    evidence = build_evidence(
        "requestParameters.instancesSet.items[].instanceId"
    )

    catalog.add(evidence)
    catalog.add(evidence)

    assert catalog.count() == 1


def test_add_all():

    catalog = EvidenceCatalog()

    evidence = [
        build_evidence(
            "requestParameters.instancesSet.items[].instanceId"
        ),
        build_evidence(
            "resources[].ARN"
        ),
    ]

    catalog.add_all(evidence)

    assert catalog.count() == 2
