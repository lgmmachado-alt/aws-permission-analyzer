from awspa.cloudtrail_session import CloudTrailSession


def main():

    session = CloudTrailSession()

    cloudtrail = session.client("cloudtrail")

    paginator = cloudtrail.get_paginator(
        "lookup_events"
    )

    print()
    print("=" * 70)
    print("LAST EVENTS")
    print("=" * 70)

    total = 0

    for page in paginator.paginate(MaxResults=10):

        for event in page.get("Events", []):

            total += 1

            print()
            print(f"Event #{total}")
            print("-" * 50)
            print("Username   :", event.get("Username"))
            print("EventName  :", event.get("EventName"))
            print("EventSource:", event.get("EventSource"))
            print("EventTime  :", event.get("EventTime"))
            print("EventId    :", event.get("EventId"))

            if total >= 10:
                return


if __name__ == "__main__":
    main()
