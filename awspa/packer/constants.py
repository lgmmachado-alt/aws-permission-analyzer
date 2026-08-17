"""
AWS IAM Policy size constants.
"""

from __future__ import annotations

#
# AWS IAM Managed Policy
#
# AWS counts the JSON after removing whitespace.
# We keep a safety margin to avoid generating
# documents too close to the service limit.
#

IAM_POLICY_MAX_SIZE = 6144

SAFETY_MARGIN = 128

DEFAULT_POLICY_SIZE = (
    IAM_POLICY_MAX_SIZE - SAFETY_MARGIN
)
