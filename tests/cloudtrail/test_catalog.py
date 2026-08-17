from awspa.cloudtrail.catalog import CloudTrailCatalog

from tests.engine.test_ec2_extractor import (
    load_event,
)


def test_catalog_creation():

    event = load_event(
        "ec2_DescribeImages.json"
    )

    catalog = CloudTrailCatalog()

    stats = catalog.build([event])

    assert "ec2" in stats

    assert stats["ec2"]["DescribeImages"] == 1
