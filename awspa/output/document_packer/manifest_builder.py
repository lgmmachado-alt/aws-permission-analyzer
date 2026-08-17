"""
Document Packing Manifest Builder.
"""

from __future__ import annotations

from awspa.output.document_packer.models import (
    PackingResult,
)


class ManifestBuilder:
    """
    Builds a manifest describing all generated
    IAM policy documents.
    """

    def build(
        self,
        result: PackingResult,
    ) -> dict:

        return {
            "policy_count": result.count,
            "total_size": result.total_size,
            "total_statements": result.total_statements,
            "documents": [
                {
                    "index": document.index,
                    "filename": document.filename,
                    "size": document.size,
                    "statements": document.statement_count,
                }
                for document in result.documents
            ],
        }
