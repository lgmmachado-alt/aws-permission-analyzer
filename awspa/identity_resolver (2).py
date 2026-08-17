"""
AWS Permission Analyzer

Configuration Loader
"""

from __future__ import annotations

import json
from pathlib import Path


class Config:

    def __init__(self, filename: str = "config.json"):

        self.filename = Path(filename)

        if not self.filename.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {filename}"
            )

        with self.filename.open(
            "r",
            encoding="utf-8"
        ) as fp:

            self.data = json.load(fp)

    @property
    def analysis_profile(self):

        return self.data["analysis_profile"]

    @property
    def log_archive_profile(self):

        return self.data["log_archive_profile"]

    @property
    def organization(self):

        return self.data["organization_id"]

    @property
    def bucket(self):

        return self.data["cloudtrail_bucket"]

    @property
    def region(self):

        return self.data.get(
            "region",
            "us-east-1"
        )
