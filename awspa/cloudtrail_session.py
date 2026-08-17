"""
AWS Permission Analyzer

CloudTrail Session

Responsável pelo acesso ao bucket centralizado
do CloudTrail.
"""

from __future__ import annotations

import boto3
from botocore.config import Config as BotoConfig

from awspa.config import Config


class CloudTrailSession:

    def __init__(self):

        self.config = Config()

        #
        # Configuração otimizada do botocore
        #
        self.boto_config = BotoConfig(

            #
            # Fundamental para downloads paralelos
            #
            max_pool_connections=50,

            #
            # Retry inteligente
            #
            retries={
                "max_attempts": 3,
                "mode": "standard",
            },

            #
            # Evita conexões presas
            #
            connect_timeout=10,
            read_timeout=60,
        )

        self.session = boto3.Session(
            profile_name=self.config.log_archive_profile,
            region_name=self.config.region,
        )

        self.region = self.config.region
        self.bucket = self.config.bucket
        self.organization = self.config.organization

        self.s3 = self.session.client(
            "s3",
            region_name=self.region,
            config=self.boto_config,
        )

        self.identity = self.session.client(
            "sts",
            region_name=self.region,
            config=self.boto_config,
        ).get_caller_identity()

        #
        # Descobre automaticamente o prefixo
        #
        self.base_prefix = self._detect_base_prefix()

    # ---------------------------------------------------------

    def _detect_base_prefix(self):

        paginator = self.s3.get_paginator(
            "list_objects_v2"
        )

        for page in paginator.paginate(
            Bucket=self.bucket,
            Delimiter="/",
        ):

            for prefix in page.get(
                "CommonPrefixes",
                [],
            ):

                root = prefix["Prefix"]

                response = self.s3.list_objects_v2(
                    Bucket=self.bucket,
                    Prefix=root + "AWSLogs/",
                    MaxKeys=1,
                )

                if response.get(
                    "KeyCount",
                    0,
                ):

                    return root + "AWSLogs/"

        raise RuntimeError(
            "AWSLogs não encontrado no bucket."
        )

    # ---------------------------------------------------------

    def client(
        self,
        service: str,
    ):

        return self.session.client(

            service,

            region_name=self.region,

            config=self.boto_config,

        )

    # ---------------------------------------------------------

    def print(self):

        print()
        print("=" * 70)
        print("CLOUDTRAIL SESSION")
        print("=" * 70)
        print(f"Profile.....: {self.config.log_archive_profile}")
        print(f"Account.....: {self.identity['Account']}")
        print(f"Region......: {self.region}")
        print(f"Bucket......: {self.bucket}")
        print(f"Organization: {self.organization}")
        print(f"Base Prefix.: {self.base_prefix}")
        print(f"ARN.........: {self.identity['Arn']}")
        print("=" * 70)
