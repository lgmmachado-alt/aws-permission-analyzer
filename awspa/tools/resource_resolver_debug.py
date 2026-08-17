from __future__ import annotations

import json
import sys
from pathlib import Path

from awspa.arn.builders.bootstrap import create_registry
from awspa.cloudtrail.parser import CloudTrailParser
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


def main() -> int:

    if len(sys.argv) != 2:

        print(
            "Uso:\n"
            "python tools/resource_resolver_debug.py <arquivo.json>"
        )

        return 1

    file = Path(sys.argv[1])

    if not file.exists():

        print(f"Arquivo não encontrado: {file}")

        return 1

    with file.open(
        encoding="utf-8"
    ) as fp:

        record = json.load(fp)

    event = CloudTrailParser.parse(record)

    if event is None:

        print("Evento inválido.")

        return 1

    resolver = ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )

    resources = resolver.resolve(
        permission=event.permission,
        document=event.raw,
        region=event.aws_region,
        account_id=event.account_id,
    )

    print("=" * 60)

    print(f"Service : {event.service}")
    print(f"Action  : {event.action}")

    print("-" * 60)

    if not resources:

        print("Nenhum recurso identificado.")

    for resource in resources:

        print(
            f"{resource.resource_type:20}"
            f"{resource.resource_id}"
        )

    print("=" * 60)

    return 0


if __name__ == "__main__":

    raise SystemExit(main())
