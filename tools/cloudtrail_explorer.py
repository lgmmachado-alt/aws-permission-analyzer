"""
AWS Permission Analyzer

CloudTrail Explorer
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from awspa.cloudtrail.explorer import CloudTrailExplorer
from awspa.cloudtrail.session import CloudTrailSession
from awspa.config import Config


# ==========================================================
# Arguments
# ==========================================================

def parse_args():

    parser = argparse.ArgumentParser(
        description="CloudTrail Explorer"
    )

    parser.add_argument(
        "--event-name",
        required=True,
        help="CloudTrail EventName",
    )

    parser.add_argument(
        "--account",
        required=True,
        help="AWS Account Id",
    )

    parser.add_argument(
        "--days",
        type=int,
        default=30,
        help="Days to search",
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=1,
        help="Maximum events",
    )

    parser.add_argument(
        "--output",
        help="Output JSON file",
    )

    return parser.parse_args()


# ==========================================================
# Main
# ==========================================================

def main():

    args = parse_args()

    config = Config.load()

    session = CloudTrailSession(
        config=config,
    )

    explorer = CloudTrailExplorer(
        session=session,
    )

    events = list(

        explorer.find(

            account=args.account,

            event_name=args.event_name,

            days=args.days,

            limit=args.limit,

        )

    )

    print()

    print("=" * 70)
    print("CLOUDTRAIL EXPLORER")
    print("=" * 70)

    print(f"Events found : {len(events)}")

    if not events:

        print("No events found.")
        return

    output = args.output

    if output is None:

        output = (
            f"tests/data/cloudtrail/"
            f"{args.event_name}.json"
        )

    Path(output).parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        output,
        "w",
        encoding="utf-8",
    ) as fp:

        json.dump(

            events[0].raw,

            fp,

            indent=4,

        )

    print(f"Saved: {output}")


# ==========================================================

if __name__ == "__main__":

    main()
