from awspa.cloudtrail_session import CloudTrailSession
from awspa.cloudtrail.scanner import CloudTrailScanner


def main():

    session = CloudTrailSession()

    session.print()

    scanner = CloudTrailScanner(session)

    total = 0

    for obj in scanner.list_objects(
        account="123456789012",
        days=30,
    ):

        total += 1

        print(
            f"[{total}] "
            f"{obj.region} "
            f"{obj.last_modified} "
            f"{obj.key}"
        )

        if total >= 20:
            break

    print()
    print(f"Objects found: {total}")


if __name__ == "__main__":
    main()
