"""
AWS Permission Analyzer

Regras de identificação de recursos IAM.
"""

from __future__ import annotations


IAM_RULES: dict[str, dict[str, str]] = {

    # ======================================================
    # Roles
    # ======================================================

    "GetRole": {
        "requestParameters.roleName": "role",
    },

    "CreateRole": {
        "requestParameters.roleName": "role",
    },

    "DeleteRole": {
        "requestParameters.roleName": "role",
    },

    "UpdateRole": {
        "requestParameters.roleName": "role",
    },

    "UpdateAssumeRolePolicy": {
        "requestParameters.roleName": "role",
    },

    "AttachRolePolicy": {
        "requestParameters.roleName": "role",
    },

    "DetachRolePolicy": {
        "requestParameters.roleName": "role",
    },

    "PutRolePolicy": {
        "requestParameters.roleName": "role",
    },

    "DeleteRolePolicy": {
        "requestParameters.roleName": "role",
    },

    "TagRole": {
        "requestParameters.roleName": "role",
    },

    "UntagRole": {
        "requestParameters.roleName": "role",
    },

    "PassRole": {
        "requestParameters.roleName": "role",
    },

    # ======================================================
    # Users
    # ======================================================

    "GetUser": {
        "requestParameters.userName": "user",
    },

    "CreateUser": {
        "requestParameters.userName": "user",
    },

    "DeleteUser": {
        "requestParameters.userName": "user",
    },

    "UpdateUser": {
        "requestParameters.userName": "user",
    },

    "AttachUserPolicy": {
        "requestParameters.userName": "user",
    },

    "DetachUserPolicy": {
        "requestParameters.userName": "user",
    },

    "PutUserPolicy": {
        "requestParameters.userName": "user",
    },

    "DeleteUserPolicy": {
        "requestParameters.userName": "user",
    },

    "TagUser": {
        "requestParameters.userName": "user",
    },

    "UntagUser": {
        "requestParameters.userName": "user",
    },

    # ======================================================
    # Groups
    # ======================================================

    "GetGroup": {
        "requestParameters.groupName": "group",
    },

    "CreateGroup": {
        "requestParameters.groupName": "group",
    },

    "DeleteGroup": {
        "requestParameters.groupName": "group",
    },

    "AddUserToGroup": {
        "requestParameters.groupName": "group",
    },

    "RemoveUserFromGroup": {
        "requestParameters.groupName": "group",
    },

    "AttachGroupPolicy": {
        "requestParameters.groupName": "group",
    },

    "DetachGroupPolicy": {
        "requestParameters.groupName": "group",
    },

    "PutGroupPolicy": {
        "requestParameters.groupName": "group",
    },

    "DeleteGroupPolicy": {
        "requestParameters.groupName": "group",
    },

    # ======================================================
    # Policies
    # ======================================================

    "GetPolicy": {
        "requestParameters.policyArn": "policy",
    },

    "CreatePolicy": {
        "requestParameters.policyName": "policy",
    },

    "DeletePolicy": {
        "requestParameters.policyArn": "policy",
    },

    "CreatePolicyVersion": {
        "requestParameters.policyArn": "policy",
    },

    "DeletePolicyVersion": {
        "requestParameters.policyArn": "policy",
    },

    "GetPolicyVersion": {
        "requestParameters.policyArn": "policy",
    },

    "ListPolicyVersions": {
        "requestParameters.policyArn": "policy",
    },

}
