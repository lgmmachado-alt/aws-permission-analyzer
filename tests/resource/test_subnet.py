from awspa.cloudtrail.event import CloudTrailEvent
from awspa.resource.extractors.ec2.subnet import SubnetExtractor


def test_extract_subnet():

    extractor = SubnetExtractor()

    event = CloudTrailEvent(
        event_id="1",
        event_time="2026-01-01",
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={
            "subnetId": "subnet-0123456789abcdef"
        },
    )

    resources = extractor.extract(event)

    assert len(resources) == 1

    assert resources[0].service == "ec2"

    assert resources[0].resource_type == "subnet"

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:subnet/subnet-0123456789abcdef"
    )


def test_extract_without_subnet():

    extractor = SubnetExtractor()

    event = CloudTrailEvent(
        event_id="2",
        event_time="2026-01-01",
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={},
    )

    resources = extractor.extract(event)

    assert resources == []
