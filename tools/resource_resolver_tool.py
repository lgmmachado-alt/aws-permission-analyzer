from __future__ import annotations

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from awspa.cloudtrail.parser import CloudTrailParser
from awspa.engine.resource_resolver import ResourceResolver


def main() -> int:

    if len(sys.argv) != 2:

        print(
            "Uso:\n"
            "python -m tools.test_resource_resolver <arquivo.json>"
        )

        return 1

    file = Path(sys.argv[1])

    if not file.exists():

        print(f"Arquivo não encontrado: {file}")

        return 1

    with file.open(
        "r",
        encoding="utf-8",
    ) as fp:

        record = json.load(fp)

    event = CloudTrailParser.parse(record)

    if event is None:

        print("Parser retornou None.")

        return 1

    resolver = ResourceResolver()

    resources = resolver.resolve(event)

    print()
    print("=" * 70)
    print("AWS Permission Analyzer - Resource Resolver")
    print("=" * 70)
    print(f"Service : {event.service}")
    print(f"Action  : {event.action}")
    print(f"User    : {event.username}")
    print(f"Region  : {event.aws_region}")
    print("=" * 70)

    if not resources:

        print("Nenhum recurso identificado.")

    else:

        print("Resources encontrados:")
        print()

        for resource in resources:

            print(
                f"{resource.resource_type:<25}"
                f"{resource.resource_id}"
            )

    print("=" * 70)
    print()

    return 0


if __name__ == "__main__":

    raise SystemExit(main())
