"""
Document Packer Writer.
"""

from __future__ import annotations

import json
from pathlib import Path

from awspa.output.document_packer.manifest_builder import (
    ManifestBuilder,
)
from awspa.output.document_packer.models import (
    PackingResult,
)


class Writer:
    """
    Writes packed IAM policy documents to disk.
    """

    def __init__(
        self,
        output_directory: str = "output",
    ) -> None:

        self._output = Path(
            output_directory
        )

        self._manifest_builder = (
            ManifestBuilder()
        )

    def write(
        self,
        result: PackingResult,
        base_filename: str,
    ) -> None:

        self._output.mkdir(
            parents=True,
            exist_ok=True,
        )

        #
        # Single policy
        #
        if result.count == 1:

            filename = (
                f"{base_filename}.json"
            )

            result.documents[0].filename = (
                filename
            )

            self._write_json(
                filename,
                result.documents[0].document,
            )

            return

        #
        # Multiple policies
        #
        for document in result.documents:

            filename = (
                f"{base_filename}"
                f"-policy-{document.index:03d}.json"
            )

            document.filename = filename

            self._write_json(
                filename,
                document.document,
            )

        #
        # Manifest
        #
        manifest = (
            self._manifest_builder.build(
                result
            )
        )

        self._write_json(
            f"{base_filename}-manifest.json",
            manifest,
        )

    # -------------------------------------------------------------

    def _write_json(
        self,
        filename: str,
        data: dict,
    ) -> None:

        path = self._output / filename

        path.write_text(
            json.dumps(
                data,
                indent=4,
                sort_keys=True,
            ),
            encoding="utf-8",
        )
