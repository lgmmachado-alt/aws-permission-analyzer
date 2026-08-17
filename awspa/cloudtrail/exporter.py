"""
AWS Permission Analyzer

CloudTrail Exporter
"""

from __future__ import annotations

import json
from pathlib import Path

from awspa.models import CloudTrailEvent


class CloudTrailExporter:
    """
    Exporta eventos do CloudTrail para arquivos JSON.

    Utilizado principalmente para gerar massa de testes
    baseada em eventos reais.
    """

    # ---------------------------------------------------------

    def export(
        self,
        event: CloudTrailEvent,
        filename: str,
    ) -> Path:

        path = Path(filename)

        path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with path.open(
            "w",
            encoding="utf-8",
        ) as fp:

            json.dump(
                event.raw,
                fp,
                indent=4,
            )

        return path
