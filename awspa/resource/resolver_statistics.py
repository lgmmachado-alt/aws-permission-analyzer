from __future__ import annotations

from collections import Counter


class ResolverStatistics:
    """
    Coleta estatísticas de resolução de recursos.

    Permite identificar quais serviços ainda não possuem
    Resource Extractor eficiente.
    """

    def __init__(self) -> None:

        self._resolved = Counter()
        self._unresolved = Counter()

    # ---------------------------------------------------------

    def resolved(
        self,
        service: str,
    ) -> None:

        self._resolved[service.lower()] += 1

    # ---------------------------------------------------------

    def unresolved(
        self,
        service: str,
    ) -> None:

        self._unresolved[service.lower()] += 1

    # ---------------------------------------------------------

    def print(self) -> None:

        print()
        print("=" * 60)
        print("RESOURCE RESOLVER STATISTICS")
        print("=" * 60)

        total_resolved = sum(self._resolved.values())
        total_unresolved = sum(self._unresolved.values())

        print()
        print(f"Resolved   : {total_resolved}")
        print(f"Unresolved : {total_unresolved}")

        total = total_resolved + total_unresolved

        if total:

            coverage = (
                total_resolved
                / total
                * 100
            )

            print(f"Coverage   : {coverage:.2f}%")

        print()

        if self._resolved:

            print("Resolved by service")
            print("-" * 60)

            for service, count in sorted(
                self._resolved.items(),
                key=lambda item: item[1],
                reverse=True,
            ):

                print(
                    f"{service:<30} {count:>8}"
                )

        print()

        if self._unresolved:

            print("Unresolved by service")
            print("-" * 60)

            for service, count in sorted(
                self._unresolved.items(),
                key=lambda item: item[1],
                reverse=True,
            ):

                print(
                    f"{service:<30} {count:>8}"
                )

        print("=" * 60)
        print()
