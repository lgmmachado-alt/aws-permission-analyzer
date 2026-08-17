from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
import csv

from awspa.cloudtrail_session import CloudTrailSession
from awspa.cloudtrail.scanner import CloudTrailScanner


DAYS = 5


def main():

    session = CloudTrailSession()

    scanner = CloudTrailScanner(session)

    account = input("AWS Account ID: ").strip()

    today = datetime.now(timezone.utc)

    stats = defaultdict(
        lambda: {
            "files": 0,
            "size": 0,
        }
    )

    print()
    print("=" * 70)
    print("CloudTrail Region Statistics")
    print("=" * 70)

    for obj in scanner.list_objects(
        account=account,
        days=DAYS,
    ):

        region = obj.region

        stats[region]["files"] += 1
        stats[region]["size"] += obj.size

    print()

    print(
        f"{'Region':20}"
        f"{'Files':>12}"
        f"{'Size(MB)':>15}"
    )

    print("-" * 50)

    output = Path("output")

    output.mkdir(
        exist_ok=True,
        parents=True,
    )

    with open(
        output / "cloudtrail_regions.csv",
        "w",
        newline="",
        encoding="utf-8",
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(
            [
                "Region",
                "Files",
                "SizeMB",
            ]
        )

        for region in sorted(stats):

            files = stats[region]["files"]

            size_mb = (
                stats[region]["size"]
                / 1024
                / 1024
            )

            print(
                f"{region:20}"
                f"{files:12}"
                f"{size_mb:15.2f}"
            )

            writer.writerow(
                [
                    region,
                    files,
                    round(size_mb, 2),
                ]
            )

    print()
    print("=" * 70)
    print(
        f"Regions : {len(stats)}"
    )
    print(
        f"CSV     : output/cloudtrail_regions.csv"
    )
    print("=" * 70)


if __name__ == "__main__":
    main()
