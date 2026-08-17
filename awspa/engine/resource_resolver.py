"""
AWS Permission Analyzer

Resolve recursos AWS utilizados pelos eventos do CloudTrail.
"""

from __future__ import annotations

from awspa.models import CloudTrailEvent, ResourceReference
from .resource_extractors import DEFAULT_EXTRACTORS, ResourceExtractor
from .resource_resolver_stats import ResourceResolverStats


class ResourceResolver:
    """Resolve recursos utilizados por eventos do CloudTrail."""

    def __init__(
        self,
        extractors: list[ResourceExtractor] | None = None,
    ) -> None:
        self._extractors = (
            extractors if extractors is not None else DEFAULT_EXTRACTORS
        )
        self.stats = ResourceResolverStats()

    def resolve(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:

        self.stats.events += 1

        resources: list[ResourceReference] = []
        extractor_name: str | None = None

        for extractor in self._extractors:
            if not extractor.supports(event):
                continue

            extractor_name = extractor.__class__.__name__

            try:
                resources = extractor.extract(event)
            except Exception as exc:
                print(f"[ResourceResolver] {extractor_name}: {exc}")
                resources = []

            break

        resources = self._deduplicate(resources)

        if resources:
            self.stats.resolved += 1
            if extractor_name:
                self.stats.extractor_hits[extractor_name] += 1
        else:
            self.stats.unresolved += 1
            self.stats.unresolved_actions[event.permission] += 1
            self.stats.samples.setdefault(event.permission, event.raw)

        return resources

    @staticmethod
    def _deduplicate(
        resources: list[ResourceReference],
    ) -> list[ResourceReference]:
        unique: list[ResourceReference] = []
        seen: set[tuple[str, str, str, str]] = set()

        for resource in resources:
            key = (
                resource.service,
                resource.resource_type,
                resource.resource_id,
                resource.arn,
            )
            if key in seen:
                continue
            seen.add(key)
            unique.append(resource)

        return unique

    def print_stats(self) -> None:
        stats = self.stats

        print()
        print("=" * 70)
        print("RESOURCE RESOLVER")
        print("=" * 70)
        print(f"Events............. {stats.events}")
        print(f"Resolved........... {stats.resolved}")
        print(f"Unresolved......... {stats.unresolved}")
        print(f"Coverage........... {stats.coverage:.2f}%")

        if stats.extractor_hits:
            print()
            print("Extractor hits")
            print("-" * 70)
            for extractor, count in sorted(
                stats.extractor_hits.items(),
                key=lambda item: item[1],
                reverse=True,
            ):
                print(f"{extractor:<35} {count:>8}")

        if stats.unresolved_actions:
            print()
            print("Top unresolved actions")
            print("-" * 70)
            for permission, count in stats.unresolved_actions.most_common(20):
                print(f"{permission:<40} {count:>6}")

        if stats.samples:
            print()
            print("Sample unresolved events")
            print("-" * 70)
            for index, (permission, sample) in enumerate(stats.samples.items()):
                if index >= 10:
                    break
                print(permission)
                print(
                    f"  {sample.get('eventSource','')}:{sample.get('eventName','')}"
                )

        print("=" * 70)
