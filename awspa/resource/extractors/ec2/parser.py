from awspa.cloudtrail.event import CloudTrailEvent


class EC2ParameterParser:
    """
    Helper para extrair recursos dos requestParameters
    de eventos EC2 do CloudTrail.
    """

    @staticmethod
    def single(
        event: CloudTrailEvent,
        parameter: str,
    ) -> list[str]:

        params = event.request_parameters or {}

        value = params.get(parameter)

        if value:
            return [value]

        return []

    @staticmethod
    def list(
        event: CloudTrailEvent,
        root: str,
        key: str,
    ) -> list[str]:

        params = event.request_parameters or {}

        items = (
            params.get(root, {})
                  .get("items", [])
        )

        return [
            item[key]
            for item in items
            if key in item
        ]
