from awspa.knowledge.models import (
    ActionMetadata,
)


def test_action_metadata():

    metadata = ActionMetadata(

        service="ec2",

        action="DescribeImages",

        access_level="Read",

    )

    assert metadata.service == "ec2"

    assert metadata.action == "DescribeImages"

    assert metadata.access_level == "Read"
