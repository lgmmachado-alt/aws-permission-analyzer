"""
Document Bin.

Represents a single IAM policy document being packed.
"""

from __future__ import annotations

from copy import deepcopy

from awspa.output.document_packer.document_size_estimator import (
    DocumentSizeEstimator,
)


class DocumentBin:
    """
    Represents one output IAM policy.
    """

    def __init__(
        self,
        estimator: DocumentSizeEstimator,
        max_size: int = 10240,
    ) -> None:

        self._estimator = estimator
        self._max_size = max_size

        self._document = {
            "Version": "2012-10-17",
            "Statement": [],
        }

        self._size = self._estimator.estimate(
            self._document
        )

    @property
    def document(self) -> dict:

        return self._document

    @property
    def size(self) -> int:

        return self._size

    @property
    def remaining(self) -> int:

        return self._max_size - self._size

    @property
    def statement_count(self) -> int:

        return len(
            self._document["Statement"]
        )

    def can_fit(
        self,
        statement: dict,
    ) -> bool:
        """
        Returns True if the statement fits.
        """

        candidate = deepcopy(
            self._document
        )

        candidate["Statement"].append(
            statement
        )

        size = self._estimator.estimate(
            candidate
        )

        return size <= self._max_size

    def add(
        self,
        statement: dict,
    ) -> None:
        """
        Adds a statement to the document.
        """

        if not self.can_fit(statement):

            raise ValueError(
                "Statement exceeds maximum policy size."
            )

        self._document["Statement"].append(
            statement
        )

        self._size = self._estimator.estimate(
            self._document
        )

    def __len__(self) -> int:

        return self.statement_count

    def __repr__(self) -> str:

        return (
            f"DocumentBin("
            f"statements={self.statement_count}, "
            f"size={self.size})"
        )
