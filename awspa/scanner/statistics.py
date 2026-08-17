from dataclasses import dataclass
from time import perf_counter


@dataclass(slots=True)
class ScannerStatistics:

    buckets: int = 0
    objects: int = 0
    bytes: int = 0

    started: float = 0
    finished: float = 0

    def start(self):

        self.started = perf_counter()

    def stop(self):

        self.finished = perf_counter()

    @property
    def elapsed(self):

        return self.finished - self.started
