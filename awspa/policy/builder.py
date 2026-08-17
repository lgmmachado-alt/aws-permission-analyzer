from __future__ import annotations

from awspa.analysis.analysis_pipeline import AnalysisPipeline
from awspa.analysis.evidence_builder import EvidenceBuilder
from awspa.core.observed_action import ObservedAction
from awspa.debug.policy_debugger import PolicyDebugger
from awspa.policy.action_resource_index import ActionResourceIndex
from awspa.policy.metadata_statement_splitter import MetadataStatementSplitter
from awspa.policy.statement_aggregator import StatementAggregator
from awspa.policy.statement_builder import StatementBuilder
from awspa.policy.statement_optimizer import StatementOptimizer


class PolicyBuilder:
    """
    Builds a Least Privilege IAM policy from observed actions.
    """

    def __init__(
        self,
        evidence_builder: EvidenceBuilder | None = None,
        pipeline: AnalysisPipeline | None = None,
        index: ActionResourceIndex | None = None,
        aggregator: StatementAggregator | None = None,
        metadata_splitter: MetadataStatementSplitter | None = None,
        optimizer: StatementOptimizer | None = None,
        statement_builder: StatementBuilder | None = None,
    ) -> None:

        self._evidence_builder = evidence_builder or EvidenceBuilder()
        self._pipeline = pipeline or AnalysisPipeline()
        self._index = index or ActionResourceIndex()
        self._aggregator = aggregator or StatementAggregator()
        self._metadata_splitter = (
            metadata_splitter or MetadataStatementSplitter()
        )
        self._optimizer = optimizer or StatementOptimizer()
        self._statement_builder = statement_builder or StatementBuilder()

    def build(
        self,
        observations: list[ObservedAction],
    ) -> dict:

        PolicyDebugger.log("PolicyBuilder.build() iniciado")

        #
        # Build evidence
        #

        analyses = self._evidence_builder.build(observations)

        #
        # Analyze permissions
        #

        analyses = self._pipeline.analyze(analyses)

        #
        # Build Action -> Resources index
        #

        action_index = self._index.build(analyses)

        PolicyDebugger.dump_index(
            action_index,
            "output/debug/action_resource_index.json",
        )

        #
        # Group actions by identical resources
        #

        groups = self._aggregator.aggregate(action_index)

        PolicyDebugger.dump_groups(
            groups,
            "output/debug/groups_before_metadata_splitter.json",
        )

        #
        # Split groups according to IAM metadata
        #

        groups = self._metadata_splitter.split(groups)

        PolicyDebugger.dump_groups(
            groups,
            "output/debug/groups_after_metadata_splitter.json",
        )

        #
        # Remove redundant groups
        #

        groups = self._optimizer.optimize(groups)

        PolicyDebugger.dump_groups(
            groups,
            "output/debug/groups_after_optimizer.json",
        )

        #
        # Generate IAM statements
        #

        statements = self._statement_builder.build(groups)

        PolicyDebugger.dump_statements(
            statements,
            "output/debug/statements.json",
        )

        return {
            "Version": "2012-10-17",
            "Statement": statements,
        }
