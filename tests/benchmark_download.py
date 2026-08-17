import time

from awspa.cloudtrail_session import CloudTrailSession
from awspa.cloudtrail.scanner import CloudTrailScanner
from awspa.cloudtrail.downloader import CloudTrailDownloader

ACCOUNT = "123456789012"


def main():

    session = CloudTrailSession()

    scanner = CloudTrailScanner(session)

    downloader = CloudTrailDownloader(session)

    obj = next(scanner.list_objects(
        account=ACCOUNT,
        days=1,
    ))

    print(obj.key)
    print()

    t0 = time.perf_counter()

    payload = downloader.download(obj)

    t1 = time.perf_counter()

    print(f"Download: {t1-t0:.3f}s")

    print(f"Records : {len(payload.get('Records', []))}")


if __name__ == "__main__":
    main()
