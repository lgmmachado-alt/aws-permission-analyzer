from awspa.cloudtrail.event import CloudTrailEvent
from awspa.resource.extractors.ec2.security_group import (
    SecurityGroupExtractor,
)


def test_single_security_group():

    extractor = SecurityGroupExtractor()

    event = CloudTrailEvent(
        event_id="1",
        event_time="2026",
        event_source="ec2.amazonaws.com",
        event_name="CreateSecurityGroup",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={
            "groupId": "sg-0123456789abcdef0"
        },
    )

    resources = extractor.extract(event)

    assert len(resources) == 1

    assert (
        resources[0].arn
        == "arn:aws:ec2:sa-east-1:123456789012:security-group/sg-0123456789abcdef0"
    )


def test_multiple_security_groups():

    extractor = SecurityGroupExtractor()

    event = CloudTrailEvent(
        event_id="2",
        event_time="2026",
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={
            "groupSet": {
                "items": [
                    {
                        "groupId": "sg-111"
                    },
                    {
                        "groupId": "sg-222"
                    },
                ]
            }
        },
    )

    resources = extractor.extract(event)

    assert len(resources) == 2

    assert resources[0].arn.endswith("sg-111")

    assert resources[1].arn.endswith("sg-222")


def test_without_security_group():

    extractor = SecurityGroupExtractor()

    event = CloudTrailEvent(
        event_id="3",
        event_time="2026",
        event_source="ec2.amazonaws.com",
        event_name="RunInstances",
        aws_region="sa-east-1",
        account_id="123456789012",
        request_parameters={},
    )

    assert extractor.extract(event) == []
