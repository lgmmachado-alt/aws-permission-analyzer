from awspa.cloudtrail_session import CloudTrailSession


ACCESS_KEY = "AKIAEXAMPLE000000001"


def main():

    session = CloudTrailSession()

    cloudtrail = session.client("cloudtrail")

    response = cloudtrail.lookup_events(
        LookupAttributes=[
            {
                "AttributeKey": "AccessKeyId",
                "AttributeValue": ACCESS_KEY,
            }
        ],
        MaxResults=20,
    )

    events = response.get("Events", [])

    print()
    print("=" * 70)
    print("LOOKUP BY ACCESS KEY")
    print("=" * 70)
    print(f"Events found: {len(events)}")
    print()

    for event in events:

        print(event["EventTime"])
        print("Username :", event.get("Username"))
        print("Event    :", event["EventName"])
        print("Source   :", event["EventSource"])
        print("EventId  :", event["EventId"])
        print("-" * 70)


if __name__ == "__main__":
    main()
