class ScannerFilter:
    """
    Decides whether an S3 object should be processed.
    """

    def accept(
        self,
        key: str,
    ) -> bool:

        return (
            key.endswith(".json.gz")
            and "CloudTrail" in key
        )
