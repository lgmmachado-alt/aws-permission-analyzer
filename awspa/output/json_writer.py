"""
AWS Permission Analyzer

JSON Writer.
"""

from __future__ import annotations

import json
from pathlib import Path

from awspa.output.output_paths import OutputPaths
from awspa.output.output_result import OutputResult
from awspa.output.document_packer.manifest_builder import (
    ManifestBuilder,
)


class JsonWriter:
    """
    Writes JSON artifacts to disk.
    """

    def __init__(self) -> None:

        self._manifest_builder = ManifestBuilder()

    # ------------------------------------------------------------------

    def write(
        self,
        paths: OutputPaths,
        result: OutputResult,
    ) -> None:

        paths.ensure()

        packing = result.packed_documents

        #
        # Backward compatibility
        #
        if packing is None:

            self._write_json(
                paths.single_policy,
                result.document,
            )

            return

        #
        # Single policy
        #
        if packing.count == 1:

            packing.documents[0].filename = (
                paths.single_policy.name
            )

            self._write_json(
                paths.single_policy,
                packing.documents[0].document,
            )

            return

        #
        # Multiple policies
        #
        for document in packing.documents:

            filename = paths.numbered_policy(
                document.index
            )

            document.filename = filename.name

            self._write_json(
                filename,
                document.document,
            )

        #
        # Manifest
        #
        manifest = self._manifest_builder.build(
            packing
        )

        self._write_json(
            paths.manifest,
            manifest,
        )

    # ------------------------------------------------------------------

    @staticmethod
    def _write_json(
        filename: Path,
        data: dict,
    ) -> Path:

        filename.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            filename,
            "w",
            encoding="utf-8",
        ) as fp:

            json.dump(
                data,
                fp,
                indent=2,
                ensure_ascii=False,
            )

        return filename
