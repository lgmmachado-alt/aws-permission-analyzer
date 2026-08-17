"""
Export Service.
"""

from __future__ import annotations

from awspa.packer.file_writer import FileWriter
from awspa.packer.models import PackingContext
from awspa.packer.policy_packer import PolicyPacker
from awspa.recommendations.models import RecommendationPolicy


class ExportService:
    """
    Exports generated Least Privilege policies.
    """

    def __init__(
        self,
        output_directory: str = "output",
    ) -> None:

        self._packer = PolicyPacker()

        self._writer = FileWriter(
            output_directory=output_directory,
        )

    def export(
        self,
        context: PackingContext,
        policy: RecommendationPolicy,
    ) -> None:
        """
        Export recommendation policies.
        """

        result = self._packer.pack(
            context=context,
            policy=policy,
        )

        self._writer.write(
            result
        )
