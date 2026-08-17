from awspa.output.document_packer.document_packer import (
    DocumentPacker,
)


def _statement(
    index: int,
    resources: int,
) -> dict:

    return {
        "Effect": "Allow",
        "Action": [
            f"iam:Action{index}"
        ],
        "Resource": [
            (
                "arn:aws:iam::123456789012:"
                f"role/TestRole{index}_{resource}"
            )
            for resource in range(resources)
        ],
    }


def test_document_packer_preserves_statements():

    document = {
        "Version": "2012-10-17",
        "Statement": [],
    }

    #
    # Creates a document large enough
    # to require multiple policies.
    #
    for index in range(25):

        document["Statement"].append(
            _statement(
                index=index,
                resources=30,
            )
        )

    packer = DocumentPacker()

    result = packer.pack(
        document
    )

    #
    # At least one document
    #
    assert result.count >= 1

    #
    # Every document must fit
    #
    for packed in result.documents:

        assert packed.size <= 10240

    #
    # No statement lost
    #
    original = len(
        document["Statement"]
    )

    generated = sum(
        item.statement_count
        for item in result.documents
    )

    assert original == generated
