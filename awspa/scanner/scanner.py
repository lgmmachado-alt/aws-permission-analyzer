from collections.abc import Iterator

from awspa.scanner.filters import ScannerFilter
from awspa.scanner.paginator import ScannerPaginator
from awspa.scanner.statistics import ScannerStatistics


class Scanner:

    def __init__(
        self,
        client,
    ):

        self._stats = ScannerStatistics()
        self._filter = ScannerFilter()
        self._paginator = ScannerPaginator(client)

    def scan(
        self,
        bucket: str,
    ) -> Iterator[str]:

        self._stats.start()

        for obj in self._paginator.paginate(bucket):

            key = obj["Key"]

            if not self._filter.accept(key):
                continue

            self._stats.objects += 1

            self._stats.bytes += obj["Size"]

            yield key

        self._stats.stop()

    @property
    def statistics(self):

        return self._stats
