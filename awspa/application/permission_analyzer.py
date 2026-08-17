from collections.abc import Iterable

from awspa.analyzer.analyzer import Analyzer
from awspa.cloudtrail.iterator import CloudTrailIterator
from awspa.cloudtrail.session import CloudTrailSession
from awspa.policy.builder import PolicyBuilder
from awspa.policy.optimizer import PolicyOptimizer
from awspa.policy.writer import PolicyWriter


class PermissionAnalyzer:
    """
    Orchestrates the complete Permission Analyzer pipeline.
    """

    def __init__(
        self,
        profile: str,
        region: str,
        bucket: str,
    ):

        session = CloudTrailSession(
            profile=profile,
            region=region,
        )

        self._iterator = CloudTrailIterator(
            session=session,
            bucket=bucket,
        )

        self._analyzer = Analyzer()
        self._builder = PolicyBuilder()
        self._optimizer = PolicyOptimizer()
        self._writer = PolicyWriter()

    def run(
        self,
        keys: Iterable[str],
    ) -> str:

        events = self._iterator.iterate(keys)

        observed = self._analyzer.analyze(events)

        policy = self._builder.build(observed)

        policy = self._optimizer.optimize(policy)

        return self._writer.write(policy)
