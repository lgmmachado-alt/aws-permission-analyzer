import copy
import pytest


@pytest.fixture
def empty_policy():

    return {
        "Version": "2012-10-17",
        "Statement": []
    }


@pytest.fixture
def sample_policy():

    return copy.deepcopy({
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": [
                    "ec2:*",
                    "ec2:DescribeInstances"
                ],
                "Resource": "*"
            }
        ]
    })
