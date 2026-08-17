from awspa.core.event import CloudTrailEvent


class PermissionExtractor:
    """
    Converts a CloudTrail event into an IAM action.
    """

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> str:

        service = event.event_source.split(".")[0]

        return f"{service}:{event.event_name}"
