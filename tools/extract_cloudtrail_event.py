from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:

    if len(sys.argv) != 2:

        print(
            "Uso:\n"
            "python -m tools.export_cloudtrail_sample <lookup-events.json>"
        )

        return 1

    source = Path(sys.argv[1])

    if not source.exists():

        print(f"Arquivo não encontrado: {source}")

        return 1

    with source.open(
        "r",
        encoding="utf-8",
    ) as fp:

        lookup = json.load(fp)

    events = lookup.get("Events", [])

    if not events:

        print("Nenhum evento encontrado.")

        return 1

    output_dir = Path("tests/data/cloudtrail")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    exported = 0

    for event in events:

        raw = event.get("CloudTrailEvent")

        if not raw:
            continue

        record = json.loads(raw)

        service = (
            record["eventSource"]
            .replace(".amazonaws.com", "")
        )

        action = record["eventName"]

        filename = (
            f"{service}_{action}.json"
        )

        output = output_dir / filename

        with output.open(
            "w",
            encoding="utf-8",
        ) as fp:

            json.dump(
                record,
                fp,
                indent=4,
            )

        print(f"Exportado: {output}")

        exported += 1

    print()
    print(f"{exported} evento(s) exportado(s).")

    return 0


if __name__ == "__main__":

    raise SystemExit(main())
