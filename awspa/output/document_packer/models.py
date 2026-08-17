"""
Document Packer models.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class PackedDocument:
    """
    A generated IAM policy document.
    """

    index: int

    document: dict

    size: int = 0

    filename: str = ""

    @property
    def statement_count(self) -> int:

        statements = self.document.get(
            "Statement",
            [],
        )

        if isinstance(statements, dict):
            return 1

        return len(statements)


@dataclass(slots=True)
class PackingResult:
    """
    Result produced by the DocumentPacker.
    """

    documents: list[PackedDocument] = field(
        default_factory=list,
    )

    @property
    def count(self) -> int:

        return len(self.documents)

    @property
    def total_size(self) -> int:

        return sum(
            item.size
            for item in self.documents
        )

    @property
    def total_statements(self) -> int:

        return sum(
            item.statement_count
            for item in self.documents
        )
