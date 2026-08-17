from awspa.knowledge.access_levels import (
    READ,
    WRITE,
    LIST,
    TAGGING,
    PERMISSIONS,
)


def test_access_levels():

    assert READ == "Read"

    assert WRITE == "Write"

    assert LIST == "List"

    assert TAGGING == "Tagging"

    assert PERMISSIONS == "Permissions management"
