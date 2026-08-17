"""
First Fit Decreasing Document Packing.
"""

from __future__ import annotations

from awspa.output.document_packer.document_bin import (
    DocumentBin,
)
from awspa.output.document_packer.document_size_estimator import (
    DocumentSizeEstimator,
)


class FirstFitDecreasing:
    """
    Packs IAM statements into the minimum practical
    number of IAM policy documents.
    """

    def __init__(
        self,
        estimator: DocumentSizeEstimator,
        max_document_size: int = 10240,
    ) -> None:

        self._estimator = estimator
        self._max_document_size = max_document_size

    def pack(
        self,
        document: dict,
    ) -> list[DocumentBin]:

        statements = document.get(
            "Statement",
            [],
        )

        if isinstance(
            statements,
            dict,
        ):
            statements = [statements]

        if not statements:
            return []

        ordered = sorted(
            statements,
            key=self._statement_size,
            reverse=True,
        )

        bins: list[DocumentBin] = []

        for statement in ordered:

            placed = False

            for document_bin in bins:

                if document_bin.can_fit(
                    statement
                ):

                    document_bin.add(
                        statement
                    )

                    placed = True

                    break

            if placed:
                continue

            #
            # Single statement larger than AWS limit?
            #
            if (
                self._statement_size(
                    statement
                )
                > self._max_document_size
            ):

                raise ValueError(
                    "A single IAM statement exceeds "
                    "the maximum AWS policy size."
                )

            document_bin = DocumentBin(
                estimator=self._estimator,
                max_size=self._max_document_size,
            )

            document_bin.add(
                statement
            )

            bins.append(
                document_bin
            )

        return bins

    def _statement_size(
        self,
        statement: dict,
    ) -> int:

        return self._estimator.estimate_statement(
            statement
        )
