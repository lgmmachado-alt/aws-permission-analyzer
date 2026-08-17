from __future__ import annotations

import json

from awspa.cloudtrail.exporter import CloudTrailExporter

from tests.engine.test_ec2_extractor import (
    load_event,
)


def test_export_event(tmp_path):

    event = load_event(
        "ec2_DescribeImages.json"
    )

    filename = (
        tmp_path
        / "event.json"
    )

    exporter = CloudTrailExporter()

    exporter.export(
        event,
        str(filename),
    )

    assert filename.exists()

    with filename.open(
        "r",
        encoding="utf-8",
    ) as fp:

        payload = json.load(fp)

    assert (
        payload["eventName"]
        == "DescribeImages"
    )
