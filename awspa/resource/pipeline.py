from __future__ import annotations

from collections.abc import Iterable
from collections.abc import Iterator

from awspa.arn.builders.bootstrap import create_registry
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


class ResourcePipeline:
    """
    Enriches CloudTrail events with resolved AWS resources.

    After this pipeline every CloudTrailEvent contains
    event.resources populated by the ResourceResolver.
    """

    def __init__(self):

        self._resolver = ResourceResolver(
            catalog=ActionCatalog(),
            builders=create_registry(),
        )

    # ---------------------------------------------------------

    def process(
        self,
        events: Iterable,
    ) -> Iterator:

        try:

            for event in events:

                event.resources = self._resolver.resolve(
                    permission=event.permission,
                    document=event.raw,
                    region=event.aws_region,
                    account_id=event.account,
                )

                yield event

        finally:

            #
            # Always print statistics,
            # even if processing is interrupted.
            #
            self._resolver.print_statistics()
