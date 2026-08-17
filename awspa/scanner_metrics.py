from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from time import perf_counter


@dataclass
class ScannerMetrics:

    started: float = field(default_factory=perf_counter)

    s3_calls: int = 0
    pages: int = 0

    objects: int = 0
    cloudtrail_files: int = 0
    digest_files: int = 0

    empty_pages: int = 0
    full_pages: int = 0

    regions: set = field(default_factory=set)

    region_calls: dict = field(
        default_factory=lambda: defaultdict(int)
    )

    region_files: dict = field(
        default_factory=lambda: defaultdict(int)
    )

    region_time: dict = field(
        default_factory=lambda: defaultdict(float)
    )

    def elapsed(self):

        return perf_counter() - self.started

    def print(self):

        print()
        print("=" * 70)
        print("SCANNER BENCHMARK")
        print("=" * 70)

        print(f"Elapsed..............: {self.elapsed():.2f} s")
        print()

        print(f"Regions..............: {len(self.regions)}")

        print(f"S3 Calls.............: {self.s3_calls}")
        print(f"Pages................: {self.pages}")

        print(f"Empty Pages..........: {self.empty_pages}")
        print(f"Full Pages...........: {self.full_pages}")

        print()

        print(f"Objects..............: {self.objects}")
        print(f"CloudTrail Files.....: {self.cloudtrail_files}")
        print(f"Digest Files.........: {self.digest_files}")

        if self.pages:

            avg = self.cloudtrail_files / self.pages

            print(f"Average Files/Page...: {avg:.1f}")

        print()

        print("-" * 70)

        for region in sorted(self.regions):

            print(
                f"{region:20}"
                f"{self.region_files[region]:8} files   "
                f"{self.region_calls[region]:5} calls"
            )

        print("=" * 70)
