from awspa.cloudtrail.event import CloudTrailEvent
from awspa.resource.extractors.ec2.vpc import VpcExtractor


def test_extract_vpc():

    extractor = VpcExtractor()

    event = CloudTrailEvent(
        event_id="1",
        event_time="2026",
        event_source="ec2.amazonaws.com",
        event_name="CreateVpc",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={
            "vpcId": "vpc-0123456789abcdef0"
        },
    )

    resources = extractor.extract(event)

    assert len(resources) == 1

    assert resources[0].service == "ec2"

    assert resources[0].resource_type == "vpc"

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:vpc/vpc-0123456789abcdef0"
    )


def test_without_vpc():

    extractor = VpcExtractor()

    event = CloudTrailEvent(
        event_id="2",
        event_time="2026",
        event_source="ec2.amazonaws.com",
        event_name="CreateVpc",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={},
    )

    assert extractor.extract(event) == []
