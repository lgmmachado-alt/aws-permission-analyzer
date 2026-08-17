import json

from awspa.cloudtrail.parser import CloudTrailParser


def test_parse_single_record():

    parser = CloudTrailParser()

    cloudtrail = {
        "Records": [
            {
                "eventID": "123456789",
                "eventTime": "2026-07-22T10:00:00Z",
                "eventSource": "ec2.amazonaws.com",
                "eventName": "RunInstances",
                "awsRegion": "sa-east-1",
                "userIdentity": {
                    "accountId": "123456789012",
                    "arn": "arn:aws:iam::123456789012:user/admin",
                    "type": "IAMUser",
                },
                "requestParameters": {
                    "instanceId": "i-0123456789abcdef0"
                },
                "responseElements": {},
            }
        ]
    }

    events = list(
        parser.parse(
            json.dumps(cloudtrail)
        )
    )

    assert len(events) == 1

    event = events[0]

    assert event.event_id == "123456789"

    assert event.event_name == "RunInstances"

    assert event.event_source == "ec2.amazonaws.com"

    assert event.aws_region == "sa-east-1"

    assert event.account_id == "123456789012"

    assert (
        event.user_arn
        == "arn:aws:iam::123456789012:user/admin"
    )

    assert event.principal_type == "IAMUser"

    assert event.principal_type == "IAMUser"

    assert (
        event.request_parameters["instanceId"]
        == "i-0123456789abcdef0"
    )
