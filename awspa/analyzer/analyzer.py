from collections.abc import Iterable, Iterator

from awspa.core.event import CloudTrailEvent
from awspa.core.observed_action import ObservedAction

from awspa.analyzer.recommendation_builder import RecommendationBuilder


class Analyzer:

    def __init__(self):

        self._builder = RecommendationBuilder()

    def analyze(
        self,
        events: Iterable[CloudTrailEvent],
    ) -> Iterator[ObservedAction]:

        for event in events:

            yield self._builder.build(event)
