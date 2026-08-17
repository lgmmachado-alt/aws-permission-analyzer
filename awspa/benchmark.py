from __future__ import annotations

import time


class Benchmark:

    def __init__(self):

        self._timers = {}
        self._elapsed = {}

    # ---------------------------------------------------------

    def start(self, name):

        self._timers[name] = time.perf_counter()

    # ---------------------------------------------------------

    def stop(self, name):

        if name not in self._timers:
            return

        elapsed = time.perf_counter() - self._timers[name]

        self._elapsed[name] = (
            self._elapsed.get(name, 0)
            + elapsed
        )

    # ---------------------------------------------------------

    def value(self, name):

        return self._elapsed.get(name, 0)

    # ---------------------------------------------------------

    def print(self):

        print()
        print("=" * 70)
        print("PERFORMANCE")
        print("=" * 70)

        total = 0

        overall = self._elapsed.get("TOTAL", 0)

        for name, value in self._elapsed.items():
            if name == "TOTAL":
                continue

            print(f"{name:<25}{value:>10.2f} s")

        print("-" * 70)
        print(f"{'TOTAL':<25}{overall:>10.2f} s")
