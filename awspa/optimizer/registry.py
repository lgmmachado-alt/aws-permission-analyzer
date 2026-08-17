"""
Optimizer registry.

Responsible for building and configuring the optimization pipeline.
"""

from __future__ import annotations

from .pipeline import OptimizationPipeline
from .rules.duplicate_statement import DuplicateStatementOptimizer
from .rules.statement_merge import StatementMergeOptimizer
from .rules.duplicate_permission import DuplicatePermissionOptimizer
from .rules.resource_pattern_optimizer import ResourcePatternOptimizer


def build_pipeline() -> OptimizationPipeline:

    pipeline = OptimizationPipeline()

    # 1. Remove statements idênticas
    pipeline.register(DuplicateStatementOptimizer())

    # 2. Junta statements compatíveis
    pipeline.register(StatementMergeOptimizer())

    # 3. Remove permissões redundantes
    pipeline.register(DuplicatePermissionOptimizer())

    # 4. Compacta padrões conhecidos de recursos IAM
    pipeline.register(ResourcePatternOptimizer())

    return pipeline
