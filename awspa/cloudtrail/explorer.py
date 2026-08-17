from __future__ import annotations

from awspa.cloudtrail.scanner import CloudTrailScanner
from awspa.cloudtrail.downloader import CloudTrailDownloader
from awspa.parser import CloudTrailParser


class CloudTrailExplorer:
    """
    Percorre o CloudTrail procurando eventos.

    Utilizado para engenharia, testes e depuração.
    """

    def __init__(self, session):

        self._scanner = CloudTrailScanner(session)
        self._downloader = CloudTrailDownloader(session)

    # ---------------------------------------------------------

    def find(
        self,
        account: str,
        event_name: str,
        days: int = 30,
        limit: int = 1,
        debug: bool = False,
    ):
        """
        Procura eventos pelo EventName.

        Retorna objetos CloudTrailEvent.
        """

        found = 0

        event_name = (event_name or "").strip().lower()

        for obj in self._scanner.list_objects(
            account=account,
            days=days,
        ):

            for record in self._downloader.iter_records(obj):

                current_event = (
                    record.get("eventName", "")
                    .strip()
                    .lower()
                )

                if debug:
                    print(
                        f"{current_event} | "
                        f"{record.get('eventTime')} | "
                        f"{record.get('awsRegion')}"
                    )

                if current_event != event_name:
                    continue

                event = CloudTrailParser.parse(record)

                if event is None:
                    continue

                yield event

                found += 1

                if found >= limit:
                    return
