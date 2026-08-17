"""
Document Packer.
"""

from __future__ import annotations

from awspa.packer.constants import (
    DEFAULT_POLICY_SIZE,
)
from awspa.output.document_packer.first_fit_decreasing import (
    FirstFitDecreasing,
)
from awspa.output.document_packer.document_size_estimator import (
    DocumentSizeEstimator,
)
from awspa.output.document_packer.models import (
    PackedDocument,
    PackingResult,
)


class DocumentPacker:
    """
    Packs IAM policy documents into multiple AWS-compatible
    policy documents when necessary.
    """

    def __init__(
        self,
        max_document_size: int = DEFAULT_POLICY_SIZE,
    ) -> None:

        self._estimator = (
            DocumentSizeEstimator()
        )

        self._algorithm = (
            FirstFitDecreasing(
                estimator=self._estimator,
                max_document_size=max_document_size,
            )
        )

    def pack(
        self,
        document: dict,
    ) -> PackingResult:
        """
        Packs an IAM policy document.
        """

        bins = self._algorithm.pack(
            document
        )

        #
        # Empty document
        #
        if not bins:

            result = PackingResult()

            result.documents.append(
                PackedDocument(
                    index=1,
                    document=document,
                    size=self._estimator.estimate(
                        document
                    ),
                )
            )

            return result

        result = PackingResult()

        for index, document_bin in enumerate(
            bins,
            start=1,
        ):

            result.documents.append(
                PackedDocument(
                    index=index,
                    document=document_bin.document,
                    size=document_bin.size,
                )
            )

        return result
