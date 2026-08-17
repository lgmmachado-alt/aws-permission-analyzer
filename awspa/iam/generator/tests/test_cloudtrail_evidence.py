from pathlib import Path

from awspa.iam.generator.catalog.cloudtrail_path_observer import (
    CloudTrailPathObserver,
)
from awspa.iam.generator.catalog.evidence_mapper import (
    EvidenceMapper,
)


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "tests"
    / "data"
    / "cloudtrail"
)


def build_mapper():
    observer = CloudTrailPathObserver(
        DATA_DIR
    )

    observations = observer.observe()

    return EvidenceMapper(), observations


def test_describe_images_evidence():

    mapper, observations = build_mapper()

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeImages",
        resource_type="image",
        candidate_paths=[
            "requestParameters.imagesSet.items[].imageId",
        ],
    )

    assert len(result) == 1

    evidence = result[0]

    assert evidence.service == "ec2"
    assert evidence.action == "DescribeImages"
    assert evidence.resource_type == "image"
    assert (
        evidence.path
        == "requestParameters.imagesSet.items[].imageId"
    )
    assert evidence.occurrences == 1


def test_describe_instance_status_evidence():

    mapper, observations = build_mapper()

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeInstanceStatus",
        resource_type="instance",
        candidate_paths=[
            "requestParameters.instancesSet.items[].instanceId",
        ],
    )

    assert len(result) == 1

    evidence = result[0]

    assert evidence.service == "ec2"
    assert evidence.action == "DescribeInstanceStatus"
    assert evidence.resource_type == "instance"


def test_describe_addresses_evidence():

    mapper, observations = build_mapper()

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeAddresses",
        resource_type="elastic-ip",
        candidate_paths=[
            (
                "requestParameters.filterSet.items[]."
                "valueSet.items[].value"
            ),
        ],
    )

    assert len(result) == 1

    evidence = result[0]

    assert evidence.service == "ec2"
    assert evidence.action == "DescribeAddresses"
    assert evidence.resource_type == "elastic-ip"


def test_describe_instances_evidence():

    mapper, observations = build_mapper()

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeInstances",
        resource_type="instance",
        candidate_paths=[
            "requestParameters.instancesSet.items[].instanceId",
        ],
    )

    assert len(result) == 1

    evidence = result[0]

    assert evidence.service == "ec2"
    assert evidence.action == "DescribeInstances"
    assert evidence.resource_type == "instance"


def test_describe_volumes_has_no_identifier_evidence():

    mapper, observations = build_mapper()

    result = mapper.map(
        observations=observations,
        service="ec2",
        action="DescribeVolumes",
        resource_type="volume",
        candidate_paths=[
            "requestParameters.volumeSet.items[].volumeId",
        ],
    )

    assert result == []
