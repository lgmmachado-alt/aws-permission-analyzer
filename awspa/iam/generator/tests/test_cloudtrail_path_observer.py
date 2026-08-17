from pathlib import Path

from awspa.iam.generator.catalog.cloudtrail_path_observer import (
    CloudTrailPathObserver,
)


DATA_DIR = (
    Path(__file__).resolve().parents[4]
    / "tests"
    / "data"
    / "cloudtrail"
)


def test_observer_finds_instance_id_path():

    observer = CloudTrailPathObserver(
        DATA_DIR
    )

    paths = observer.observe()

    assert (
        "requestParameters.instancesSet.items[].instanceId"
        in paths
    )


def test_observer_does_not_find_volume_id_without_evidence():

    observer = CloudTrailPathObserver(
        DATA_DIR
    )

    paths = observer.observe()

    assert (
        "requestParameters.volumeSet.items[].volumeId"
        not in paths
    )


def test_observer_finds_image_id_path():

    observer = CloudTrailPathObserver(
        DATA_DIR
    )

    paths = observer.observe()

    assert (
        "requestParameters.imagesSet.items[].imageId"
        in paths
    )


def test_observer_finds_elastic_ip_path():

    observer = CloudTrailPathObserver(
        DATA_DIR
    )

    paths = observer.observe()

    assert (
        "requestParameters.filterSet.items[]."
        "valueSet.items[].value"
        in paths
    )


def test_observer_does_not_invent_resource_types():

    observer = CloudTrailPathObserver(
        DATA_DIR
    )

    paths = observer.observe()

    assert (
        "requestParameters.instancesSet.items[]."
        "securityGroupId"
        not in paths
    )


def test_observer_counts_files():

    observer = CloudTrailPathObserver(
        DATA_DIR
    )

    observer.observe()

    assert observer.files_count() == 7
