from __future__ import annotations

from pathlib import Path

from awspa.cloudtrail import CloudTrailExplorer
from awspa.cloudtrail.exporter import CloudTrailExporter
from awspa.cloudtrail_session import CloudTrailSession


def register_export(subparsers):

    parser = subparsers.add_parser(
        "export",
        help="Export CloudTrail events",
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

    parser.set_defaults(
        func=run,
    )


def run(args):

    print()
    print("=" * 70)
    print("CloudTrail Export")
    print("=" * 70)

    #
    # Inicializa a sessão do CloudTrail
    #
    session = CloudTrailSession()

    explorer = CloudTrailExplorer(
        session=session,
    )

    exporter = CloudTrailExporter()

    #
    # Procura o evento
    #
    events = explorer.find(
        account=args.account,
        event_name=args.event_name,
        days=args.days,
        limit=args.limit,
        debug=True,
    )

    event = next(events, None)

    if event is None:

        print()
        print("No matching event found.")

        return 1

    #
    # Define o arquivo de saída
    #
    output = args.output

    if output is None:

        service = getattr(
            event,
            "service",
            "cloudtrail",
        ).lower()

        output = (
            Path("tests")
            / "data"
            / "cloudtrail"
            / f"{service}_{args.event_name}.json"
        )

    #
    # Exporta
    #
    exporter.export(
        event,
        str(output),
    )

    print()
    print(f"Saved : {output}")

    return 0
