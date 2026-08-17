from __future__ import annotations

from .models import FindingCollection
from .rules import UnusedPermissionsRule


class FindingEngine:

    def __init__(self):

        self._rules = [

            UnusedPermissionsRule(),

        ]

    # ---------------------------------------------------------

    def register(
        self,
        rule,
    ):

        self._rules.append(rule)

    # ---------------------------------------------------------

    def build(
        self,
        results,
    ) -> FindingCollection:

        collection = FindingCollection()

        for rule in self._rules:

            for finding in rule.evaluate(results):

                collection.add(finding)

        return collection
