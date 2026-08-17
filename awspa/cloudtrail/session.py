from dataclasses import dataclass

import boto3

from botocore.client import BaseClient
from botocore.config import Config


@dataclass(slots=True)
class CloudTrailSession:
    """
    Creates AWS clients used by the CloudTrail module.
    """

    profile: str
    region: str

    def s3_client(self) -> BaseClient:

        session = boto3.Session(
            profile_name=self.profile,
            region_name=self.region,
        )

        config = Config(
            #
            # Connection pool
            #
            max_pool_connections=64,

            #
            # Adaptive retries
            #
            retries={
                "max_attempts": 10,
                "mode": "adaptive",
            },

            #
            # Timeouts
            #
            connect_timeout=10,
            read_timeout=120,

            #
            # TCP Keep Alive
            #
            tcp_keepalive=True,
        )

        return session.client(
            "s3",
            config=config,
        )
