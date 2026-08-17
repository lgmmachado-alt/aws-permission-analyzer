from __future__ import annotations


class IAMActionNormalizer:
    """
    Corrige ações IAM conhecidamente incompatíveis com
    o IAM Access Analyzer.
    """

    _ACTION_MAP = {
        "s3:getbucketreplication": "s3:GetReplicationConfiguration",
        "s3:listbuckets": "s3:ListAllMyBuckets",
        "s3:getbucketlifecycle": "s3:GetLifecycleConfiguration",
        "s3:getbucketencryption": "s3:GetEncryptionConfiguration",
    }

    @classmethod
    def normalize(cls, action: str) -> str:
        return cls._ACTION_MAP.get(
            action.lower(),
            action,
        )
