from __future__ import annotations

from collections import Counter


class ResolverStatistics:
    """
    Collects ResourceResolver statistics.

    Allows identifying:

    - resolved resources
    - unresolved resources
    - missing paths
    - missing builders
    - missing builder implementations
    """

    def __init__(self) -> None:

        self._resolved = Counter()
        self._unresolved = Counter()

        self._missing_paths = Counter()
        self._missing_builder = Counter()
        self._missing_builder_impl = Counter()
        self._global_only = Counter()

    # ---------------------------------------------------------
    def global_only(
        self,
        service: str,
    ) -> None:

        self._global_only[service] += 1

    def resolved(
        self,
        service: str,
    ) -> None:

        self._resolved[service] += 1

    # ---------------------------------------------------------

    def unresolved(
        self,
        service: str,
    ) -> None:

        self._unresolved[service] += 1

    # ---------------------------------------------------------

    def missing_paths(
        self,
        service: str,
    ) -> None:

        self._missing_paths[service] += 1

    # ---------------------------------------------------------

    def missing_builder(
        self,
        service: str,
    ) -> None:

        self._missing_builder[service] += 1

    # ---------------------------------------------------------

    def missing_builder_impl(
        self,
        builder: str,
    ) -> None:

        self._missing_builder_impl[builder] += 1

    # ---------------------------------------------------------

    @staticmethod
    def _print_counter(
        title: str,
        counter: Counter,
    ) -> None:

        if not counter:
            return

        print()
        print(title)
        print("-" * 60)

        for name, count in sorted(
            counter.items(),
            key=lambda item: item[1],
            reverse=True,
        ):
            print(
                f"{name:<35}{count:>8}"
            )

    # ---------------------------------------------------------

    def print(self) -> None:

        total_resolved = sum(
            self._resolved.values()
        )

        total_global = sum(
            self._global_only.values()
        )

        total_unresolved = sum(
            self._unresolved.values()
        )

        total = (
            total_resolved
            + total_unresolved
        )

        print(
            f"Global Only: {total_global}"
        )

        print()
        print("=" * 60)
        print("RESOURCE RESOLVER STATISTICS")
        print("=" * 60)

        print(
            f"Resolved   : {total_resolved}"
        )

        print(
            f"Unresolved : {total_unresolved}"
        )

        if total:

            print(
                f"Coverage   : "
                f"{100 * total_resolved / total:.2f}%"
            )

        self._print_counter(
            "Resolved by service",
            self._resolved,
        )

        self._print_counter(
            "Global-only actions",
            self._global_only,
        )

        self._print_counter(
            "Unresolved by service",
            self._unresolved,
        )

        self._print_counter(
            "Missing metadata paths",
            self._missing_paths,
        )

        self._print_counter(
            "Missing builder",
            self._missing_builder,
        )

        self._print_counter(
            "Missing builder implementation",
            self._missing_builder_impl,
        )

        print()
        print("=" * 60)
