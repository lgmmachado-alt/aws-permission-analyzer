import json
from pathlib import Path

from awspa.packer.file_writer import FileWriter
from awspa.packer.policy_packer import PolicyPacker
from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationResource,
    RecommendationStatement,
)


def _statement(
    index: int,
    resources: int,
) -> RecommendationStatement:

    statement = RecommendationStatement(
        effect="Allow",
    )

    statement.actions.append(
        f"iam:TestAction{index}"
    )

    for resource in range(resources):

        statement.resources.append(
            RecommendationResource(
                service="iam",
                resource_type="role",
                resource_id=f"Role{index}_{resource}",
                arn=(
                    "arn:aws:iam::123456789012:"
                    f"role/TestRole{index}_{resource}"
                ),
            )
        )

    return statement


def test_file_writer_integration(
    tmp_path: Path,
):

    #
    # Build recommendation policy
    #
    policy = RecommendationPolicy()

    for index in range(25):

        policy.statements.append(
            _statement(
                index=index,
                resources=30,
            )
        )

    #
    # Pack policies
    #
    packer = PolicyPacker()

    result = packer.pack(
        identity="test-user",
        account_id="123456789012",
        policy=policy,
    )

    #
    # Write files
    #
    writer = FileWriter(
        output_directory=str(tmp_path)
    )

    writer.write(result)

    #
    # Manifest
    #
    manifest = (
        tmp_path
        / "test-user_123456789012_manifest.json"
    )

    assert manifest.exists()

    manifest_data = json.loads(
        manifest.read_text(
            encoding="utf-8"
        )
    )

    assert (
        manifest_data["identity"]
        == "test-user"
    )

    assert (
        manifest_data["account_id"]
        == "123456789012"
    )

    assert (
        manifest_data["policy_count"]
        == result.count
    )

    #
    # Every generated policy
    #
    total_statements = 0

    for packed in result.policies:

        policy_file = (
            tmp_path
            / packed.filename
        )

        assert policy_file.exists()

        document = json.loads(
            policy_file.read_text(
                encoding="utf-8"
            )
        )

        assert (
            document["Version"]
            == "2012-10-17"
        )

        assert "Statement" in document

        statements = document["Statement"]

        if isinstance(
            statements,
            dict,
        ):
            statements = [statements]

        total_statements += len(
            statements
        )

    #
    # No statement lost
    #
    assert (
        total_statements
        == len(policy.statements)
    )
