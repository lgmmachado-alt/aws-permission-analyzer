from awspa.cloudtrail.reader import CloudTrailReader
from awspa.cloudtrail_session import CloudTrailSession
from awspa.iam_identity_service import IAMIdentityService


def main():

    session = CloudTrailSession()

    identity = IAMIdentityService(
        session
    ).get_identity(
        "test-user"
    )

    reader = CloudTrailReader(session)

    total = 0

    for event in reader.read(
        account=identity.account_id,
        identity=identity,
        days=30,
    ):

        total += 1

        print(
            event.permission
        )

        if total >= 20:
            break

    print()
    print(f"Events: {total}")


if __name__ == "__main__":
    main()
