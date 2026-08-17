from collections import Counter

from awspa.iam.generator.catalog.evidence_mapper import (
    EvidenceMapper,
    PathEvidence,
)


INSTANCE_PATH = (
    "requestParameters.instancesSet.items[].instanceId"
)

VOLUME_PATH = (
    "requestParameters.volumeSet.items[].volumeId"
)


def test_maps_observed_path():

    mapper = EvidenceMapper()

    observations = Counter(
        {
            INSTANCE_PATH: 2,
        }
    )

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
        candidate_paths=[
            INSTANCE_PATH,
        ],
    )

    assert result == [
        PathEvidence(
            service="ec2",
            action="DescribeInstances",
            resource_type="instance",
            path=INSTANCE_PATH,
            occurrences=2,
        )
    ]


def test_ignores_candidate_without_evidence():

    mapper = EvidenceMapper()

    observations = Counter()

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeVolumes",
        resource_type="volume",
        candidate_paths=[
            VOLUME_PATH,
        ],
    )

    assert result == []


def test_ignores_unknown_observed_paths():

    mapper = EvidenceMapper()

    observations = Counter(
        {
            "requestParameters.unknown": 10,
        }
    )

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
        candidate_paths=[
            INSTANCE_PATH,
        ],
    )

    assert result == []


def test_maps_multiple_observed_paths():

    mapper = EvidenceMapper()

    second_path = (
        "resources[].ARN"
    )

    observations = Counter(
        {
            INSTANCE_PATH: 3,
            second_path: 1,
        }
    )

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
        candidate_paths=[
            INSTANCE_PATH,
            second_path,
        ],
    )

    assert result == [
        PathEvidence(
            service="ec2",
            action="DescribeInstances",
            resource_type="instance",
            path=INSTANCE_PATH,
            occurrences=3,
        ),
        PathEvidence(
            service="ec2",
            action="DescribeInstances",
            resource_type="instance",
            path=second_path,
            occurrences=1,
        ),
    ]
