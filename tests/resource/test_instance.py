from awspa.cloudtrail.event import CloudTrailEvent
from awspa.resource.extractors.ec2.instance import InstanceExtractor


def test_extract_start_instances():

    extractor = InstanceExtractor()

    event = CloudTrailEvent(
        event_id="1",
        event_time="2026-01-01T00:00:00Z",
        event_source="ec2.amazonaws.com",
        event_name="StartInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={
            "instancesSet": {
                "items": [
                    {"instanceId": "i-1234567890abcdef0"}
                ]
            }
        },
    )

    resources = extractor.extract(event)

    assert len(resources) == 1

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:instance/i-1234567890abcdef0"
    )

    assert resources[0].service == "ec2"

    assert resources[0].resource_type == "instance"


def test_extract_multiple_instances():

    extractor = InstanceExtractor()

    event = CloudTrailEvent(
        event_id="2",
        event_time="2026-01-01T00:00:00Z",
        event_source="ec2.amazonaws.com",
        event_name="StopInstances",
        aws_region="us-east-1",
        account_id="999999999999",
        request_parameters={
            "instancesSet": {
                "items": [
                    {"instanceId": "i-111"},
                    {"instanceId": "i-222"},
                ]
            }
        },
    )

    resources = extractor.extract(event)

    assert len(resources) == 2

    assert (
        resources[0].arn
        == "arn:aws:ec2:us-east-1:999999999999:instance/i-111"
    )

    assert (
        resources[1].arn
        == "arn:aws:ec2:us-east-1:999999999999:instance/i-222"
    )


def test_extract_without_instances():

    extractor = InstanceExtractor()

    event = CloudTrailEvent(
        event_id="3",
        event_time="2026-01-01",
        event_source="ec2.amazonaws.com",
        event_name="StartInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={},
    )

    resources = extractor.extract(event)

    assert resources == []


def test_extract_run_instances_request_parameter():

    extractor = InstanceExtractor()

    event = CloudTrailEvent(
        event_id="4",
        event_time="2026-01-01",
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={
            "instanceId": "i-run123"
        },
    )

    resources = extractor.extract(event)

    assert len(resources) == 1

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:instance/i-run123"
    )
