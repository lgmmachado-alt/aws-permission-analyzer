from awspa.parser import CloudTrailParser

sample = {
    "eventTime": "2026-06-30T12:00:00Z",
    "eventSource": "iam.amazonaws.com",
    "eventName": "GetUser",
    "recipientAccountId": "123456789012",
    "awsRegion": "us-east-1",
    "eventType": "AwsApiCall",
    "sourceIPAddress": "1.2.3.4",
    "userAgent": "aws-cli",
    "userIdentity": {
        "userName": "luciano",
        "arn": "arn:aws:iam::123456789012:user/luciano",
        "principalId": "ABC123",
        "accessKeyId": "AKIA123456789"
    }
}

event = CloudTrailParser.parse_record(sample)

print(event)
print()
print(event.permission)
