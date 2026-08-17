"""
AWS Permission Analyzer

Output Pipeline.
"""

from __future__ import annotations

from awspa.output.output_result import OutputResult
from awspa.output.document_packer.document_packer import (
    DocumentPacker,
)
from awspa.output.policy_grouper import PolicyGrouper
from awspa.output.policy_sorter import PolicySorter
from awspa.output.iam_serializer import IAMSerializer

from awspa.optimizer.pipeline import OptimizationPipeline

from awspa.optimizer.global_resource_optimizer import (
    GlobalResourceOptimizer,
)
from awspa.optimizer.empty_resource_optimizer import (
    EmptyResourceOptimizer,
)
from awspa.optimizer.duplicate_resource_optimizer import (
    DuplicateResourceOptimizer,
)
from awspa.optimizer.statement_merger import (
    StatementMerger,
)
from awspa.optimizer.rules.duplicate_permission import (
    DuplicatePermissionOptimizer,
)
from awspa.optimizer.rules.resource_pattern_optimizer import (
    ResourcePatternOptimizer,
)
from awspa.optimizer.iam_action_normalizer import (
    IAMActionNormalizer,
)

from awspa.validator.pipeline import ValidationPipeline
from awspa.validator.models import ValidationResult


class OutputPipeline:
    """
    Builds the final IAM policy document.
    """

    def __init__(
        self,
        grouper: PolicyGrouper | None = None,
        sorter: PolicySorter | None = None,
        serializer: IAMSerializer | None = None,
        optimizer: OptimizationPipeline | None = None,
        validator_pipeline: ValidationPipeline | None = None,
    ) -> None:

        self.grouper = grouper or PolicyGrouper()
        self.sorter = sorter or PolicySorter()
        self.serializer = serializer or IAMSerializer()
        self.document_packer = DocumentPacker()

        #
        # Optimization Pipeline
        #
        if optimizer is None:

            self.optimizer = OptimizationPipeline()

            self.optimizer.register(
                GlobalResourceOptimizer()
            )

            self.optimizer.register(
                StatementMerger()
            )

            self.optimizer.register(
                DuplicateResourceOptimizer()
            )

            self.optimizer.register(
                ResourcePatternOptimizer()
            )

            self.optimizer.register(
                DuplicatePermissionOptimizer()
            )

            self.optimizer.register(
                EmptyResourceOptimizer()
            )

        else:

            self.optimizer = optimizer

        #
        # Validation Pipeline
        #
        self.validator_pipeline = (
            validator_pipeline
            or ValidationPipeline()
        )

    # ------------------------------------------------------------------

    def build(
        self,
        recommendation,
    ) -> OutputResult:

        #
        # Group
        #
        policy = self.grouper.group(
            recommendation
        )

        #
        # Sort
        #
        policy = self.sorter.sort(
            policy
        )

        #
        # Serialize
        #
        document = self.serializer.serialize(
            policy
        )

        #
        # Optimize
        #
        optimization = self.optimizer.optimize(
            document
        )

        document = optimization.policy

        #
        # Normalize IAM Actions
        #
        for statement in document.get(
            "Statement",
            [],
        ):

            actions = statement.get(
                "Action"
            )

            if actions is None:
                continue

            if isinstance(actions, str):
                actions = [actions]

            normalized = [
                IAMActionNormalizer.normalize(
                    action
                )
                for action in actions
            ]

            statement["Action"] = (
                normalized[0]
                if len(normalized) == 1
                else normalized
            )

        #
        # Pack BEFORE validation.
        #
        packing = self.document_packer.pack(
            document
        )

        #
        # Validate each final policy independently.
        #
        validation = ValidationResult()

        for packed_document in (
            packing.documents
        ):

            result = (
                self.validator_pipeline.validate(
                    packed_document.document
                )
            )

            validation.merge(result)

        return OutputResult(
            policy=document,
            document=document,
            packed_documents=packing,
            validation=validation,
        )
