from awspa.cloudtrail_session import CloudTrailSession
from awspa.cloudtrail.scanner import CloudTrailScanner
from awspa.cloudtrail.downloader import CloudTrailDownloader


def main():

    session = CloudTrailSession()

    scanner = CloudTrailScanner(session)

    downloader = CloudTrailDownloader(session)

    for obj in scanner.list_objects(
        account="123456789012",
        days=30,
    ):

        print()
        print("=" * 70)
        print(obj.key)
        print("=" * 70)

        payload = downloader.download(obj)

        print(f"Payload type : {type(payload)}")
        print(f"Records......: {len(payload.get('Records', []))}")

        if payload.get("Records"):

            record = payload["Records"][0]

            print()
            print("Primeiro evento")
            print("----------------")
            print("Event Name :", record.get("eventName"))
            print("Event Time :", record.get("eventTime"))
            print("Event Src  :", record.get("eventSource"))

        break


if __name__ == "__main__":
    main()
