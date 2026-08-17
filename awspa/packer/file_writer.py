"""
Policy File Writer.
"""

from __future__ import annotations

import json
from pathlib import Path

from awspa.packer.manifest_builder import (
    ManifestBuilder,
)
from awspa.packer.models import (
    PackingResult,
)
from awspa.packer.policy_document_builder import (
    PolicyDocumentBuilder,
)


class FileWriter:
    """
    Writes generated policies and manifest.
    """

    def __init__(
        self,
        output_directory: str = "output",
    ) -> None:

        self._output = Path(
            output_directory
        )

        self._manifest = ManifestBuilder()

        self._document_builder = (
            PolicyDocumentBuilder()
        )

    def write(
        self,
        result: PackingResult,
    ) -> None:

        self._output.mkdir(
            parents=True,
            exist_ok=True,
        )

        #
        # Policies
        #
        for policy in result.policies:

            filename = (
                f"{result.context.identity}_"
                f"{result.context.account_id}_"
                f"policy-{policy.index:03d}.json"
            )

            policy.filename = filename

            path = self._output / filename

            document = (
                self._document_builder.build(
                    policy.policy
                )
            )

            path.write_text(
                json.dumps(
                    document,
                    indent=4,
                    sort_keys=True,
                ),
                encoding="utf-8",
            )

        #
        # Manifest
        #
        manifest = self._manifest.build(
            result
        )

        manifest_name = (
            f"{result.context.identity}_"
            f"{result.context.account_id}_"
            "manifest.json"
        )

        (
            self._output / manifest_name
        ).write_text(
            json.dumps(
                manifest,
                indent=4,
                sort_keys=True,
            ),
            encoding="utf-8",
        )
