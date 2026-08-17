import json

import boto3

from awspa.validator.aws_simulator_client import AwsSimulatorClient

session = boto3.Session(
    profile_name="Unicred-Inteligencia-Negocios"
)

client = AwsSimulatorClient(session)

policy = {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "iam:GetRole"
            ],
            "Resource": [
                "*"
            ],
        }
    ],
}

results = client.simulate(
    policy=policy,
    actions=[
        "iam:GetRole",
    ],
    resources=[
        "*",
    ],
)

print(
    json.dumps(
        results,
        indent=2,
        default=str,
    )
)
