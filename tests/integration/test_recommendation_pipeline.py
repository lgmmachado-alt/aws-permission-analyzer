from __future__ import annotations

import json
from pathlib import Path

from awspa.cloudtrail.parser import CloudTrailParser
from awspa.policy_models import GrantedPermission
from awspa.recommendations.pipeline import RecommendationPipeline


def load_event(name: str):

    path = (
        Path(__file__).parent.parent
        / "data"
        / "cloudtrail"
        / name
    )

    with open(path, encoding="utf-8") as fp:
        record = json.load(fp)

    return CloudTrailParser.parse_record(record)


def test_pipeline_describe_images():

    event = load_event(
        "ec2_DescribeImages.json"
    )

    permission = GrantedPermission(

        action="ec2:DescribeImages",

        effect="Allow",

        resource="*",

    )

    permission.events.append(
        event
    )

    policy = RecommendationPipeline().build(
        [permission]
    )

    assert len(policy.statements) == 1

    statement = policy.statements[0]

    assert statement.action == "ec2:DescribeImages"

    assert len(statement.resources) == 1

    assert (
        statement.resources[0].resource_id
        ==
        "ami-0edcf5aeaab47a40e"
    )

    assert (
        statement.resources[0].arn
        ==
        "arn:aws:ec2:us-east-1::image/ami-0edcf5aeaab47a40e"
    )
