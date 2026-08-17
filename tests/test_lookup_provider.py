from awspa.cloudtrail_session import CloudTrailSession
from awspa.iam_identity_service import IAMIdentityService
from awspa.iam_session import IAMSession
from awspa.providers.cloudtrail_lookup import CloudTrailLookupProvider


PROFILE = "test-profile"
USERNAME = "test-user"


def main():

    iam = IAMSession(PROFILE)

    identity = IAMIdentityService(
        iam
    ).get_identity(USERNAME)

    session = CloudTrailSession()

    provider = CloudTrailLookupProvider(
        session
    )

    events = provider.lookup(
        identity,
        days=30,
    )

    print()

    print("=" * 70)
    print("LOOKUP")
    print("=" * 70)

    print(f"Events : {len(events)}")

    print()

    for event in events[:20]:

        print(event.permission)


if __name__ == "__main__":
    main()
