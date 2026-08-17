from __future__ import annotations

from awspa.engine.arn.resolver import ResourceArnResolver
from awspa.models import ResourceReference


def test_image_arn():

    resource = ResourceReference(

        arn="",

        service="ec2",

        resource_type="image",

        resource_id="ami-0edcf5aeaab47a40e",

        account="123456789012",

        region="us-east-1",

    )

    arn = ResourceArnResolver().resolve(
        resource
    )

    assert arn == (
        "arn:aws:ec2:us-east-1::image/"
        "ami-0edcf5aeaab47a40e"
    )
