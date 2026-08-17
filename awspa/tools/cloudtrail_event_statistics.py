from __future__ import annotations

from collections import Counter

from awspa.cloudtrail.service import CloudTrailService
from awspa.cloudtrail_session import CloudTrailSession
from awspa.iam_identity_service import IAMIdentityService
from awspa.iam_session import IAMSession


READ_PREFIXES = (
    "Describe",
    "Get",
    "List",
    "Head",
    "Lookup",
)


class CloudTrailEventStatistics:

    def __init__(self, profile: str):

        self._iam_session = IAMSession(profile)

        self._identity_service = IAMIdentityService(
            self._iam_session
        )

        self._cloudtrail = CloudTrailService(
            CloudTrailSession()
        )

    # ------------------------------------------------------------------

    def run(
        self,
        username: str,
        days: int = 1,
    ):

        identity = self._identity_service.get_identity(
            username
        )

        if identity is None:
            raise RuntimeError(
                f"IAM identity '{username}' not found."
            )

        print()
        print("Loading CloudTrail...")

        events = self._cloudtrail.read(
            account=identity.account_id,
            identity=identity,
            days=days,
        )

        service_counter = Counter()
        event_counter = Counter()
        mutating_counter = Counter()

        total = 0

        for event in events:

            total += 1

            service = event.event_source.replace(
                ".amazonaws.com",
                "",
            )

            action = event.event_name

            service_counter[service] += 1

            event_counter[
                f"{service}:{action}"
            ] += 1

            if not action.startswith(
                READ_PREFIXES
            ):
                mutating_counter[
                    f"{service}:{action}"
                ] += 1

        #
        # Summary
        #
        print()
        print("=" * 70)
        print("SUMMARY")
        print("=" * 70)

        print(f"Events : {total}")
        print(f"Services : {len(service_counter)}")
        print(f"Actions : {len(event_counter)}")

        #
        # Services
        #
        print()
        print("=" * 70)
        print("SERVICES")
        print("=" * 70)

        for service, qty in service_counter.most_common():

            print(
                f"{qty:8}  {service}"
            )

        #
        # Top actions
        #
        print()
        print("=" * 70)
        print("TOP ACTIONS")
        print("=" * 70)

        for action, qty in event_counter.most_common(100):

            print(
                f"{qty:8}  {action}"
            )

        #
        # Mutating actions
        #
        print()
        print("=" * 70)
        print("MUTATING ACTIONS")
        print("=" * 70)

        if not mutating_counter:

            print("No mutating events found.")

        else:

            for action, qty in (
                mutating_counter.most_common()
            ):

                print(
                    f"{qty:8}  {action}"
                )


# ----------------------------------------------------------------------


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="CloudTrail Event Statistics"
    )

    parser.add_argument(
        "--identity",
        required=True,
    )

    parser.add_argument(
        "--profile",
        default="default",
    )

    parser.add_argument(
        "--days",
        type=int,
        default=1,
    )

    args = parser.parse_args()

    CloudTrailEventStatistics(
        args.profile,
    ).run(
        username=args.identity,
        days=args.days,
    )
