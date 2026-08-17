from __future__ import annotations

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor, as_completed
from time import perf_counter

from awspa.cloudtrail.downloader import CloudTrailDownloader
from awspa.cloudtrail.reader import CloudTrailReader
from awspa.cloudtrail.scanner import CloudTrailScanner
from awspa.cloudtrail.session import CloudTrailSession


class CloudTrailService:

    DEFAULT_WORKERS = 8

    def __init__(
        self,
        session: CloudTrailSession,
        workers: int = DEFAULT_WORKERS,
    ):

        self._scanner = CloudTrailScanner(session)
        self._downloader = CloudTrailDownloader(session)
        self._reader = CloudTrailReader()
        self._workers = workers

    # ------------------------------------------------------------------
    def _process_file(self, obj):

        start = perf_counter()

        payload = self._downloader.download(obj)

        download_time = perf_counter() - start

        if payload is None:
            return 0, [], download_time, 0.0

        start = perf_counter()

        events = self._reader.parse(payload)

        parse_time = perf_counter() - start

        return (
            len(payload.get("Records", [])),
            events,
            download_time,
            parse_time,
        )

    # ------------------------------------------------------------------

    def read(
        self,
        account: str,
        identity=None,
        days: int = 30,
    ):

        scanner_start = perf_counter()

        objects = list(
            self._scanner.list_objects(
                account=account,
                days=days,
            )
        )

        scanner_time = perf_counter() - scanner_start

        files_processed = 0
        records_scanned = 0
        events_returned = 0

        total_download = 0.0
        total_parse = 0.0

        worker_start = perf_counter()

        with ThreadPoolExecutor(max_workers=self._workers) as executor:

            futures = {
                executor.submit(self._process_file, obj): obj
                for obj in objects
            }

            total = len(futures)

            for future in as_completed(futures):

                obj = futures[future]

                try:

                    (
                        record_count,
                        events,
                        download_time,
                        parse_time,
                    ) = future.result()

                except Exception as ex:

                    print(f"[ERROR] {obj.key}: {ex}")

                    continue

                files_processed += 1
                records_scanned += record_count

                total_download += download_time
                total_parse += parse_time

                if (
                    files_processed % 100 == 0
                    or files_processed == total
                ):

                    print(
                        f"Processed {files_processed}/{total} files..."
                    )

                for event in events:

                    events_returned += 1
                    yield event

        worker_time = perf_counter() - worker_start

        print()
        print("=" * 70)
        print("CLOUDTRAIL SERVICE")
        print("=" * 70)
        print(f"Files processed : {files_processed}")
        print(f"Records scanned : {records_scanned}")
        print(f"Events returned : {events_returned}")
        print(f"Workers         : {self._workers}")
        print()
        print(f"Scanner         : {scanner_time:.2f}s")
        print(f"Processing      : {worker_time:.2f}s")
        print(f"Download total  : {total_download:.2f}s")
        print(f"Parse total     : {total_parse:.2f}s")
        print("=" * 70)
