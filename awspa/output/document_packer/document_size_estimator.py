"""
Document Size Estimator.
"""

from __future__ import annotations

import json


class DocumentSizeEstimator:
    """
    Estimates the serialized size of an IAM policy document.
    """

    @staticmethod
    def estimate(
        document: dict,
    ) -> int:
        """
        Estimate the serialized JSON size of a document.
        """

        return len(
            json.dumps(
                document,
                separators=(",", ":"),
            )
        )

    @staticmethod
    def estimate_statement(
        statement: dict,
    ) -> int:
        """
        Estimate the size of a document containing
        a single IAM statement.
        """

        return DocumentSizeEstimator.estimate(
            {
                "Version": "2012-10-17",
                "Statement": [
                    statement,
                ],
            }
        )
