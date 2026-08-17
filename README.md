\# AWS Permission Analyzer



AWS Permission Analyzer is a Python-based tool designed to analyze AWS IAM permissions against CloudTrail activity and generate least-privilege policy recommendations.



The project focuses on identifying permissions that are actually used, understanding the AWS resources involved, and producing policy recommendations based on observed activity.



\## Overview



The analyzer combines information from:



\- AWS IAM

\- AWS CloudTrail

\- AWS resource activity

\- IAM policies

\- Resource and ARN analysis

\- Least-privilege recommendation logic

\- Policy validation and optimization



The goal is to help identify excessive IAM permissions and provide a practical starting point for least-privilege policies.



\## Main Capabilities



\### IAM Analysis



The project can retrieve and analyze IAM identities and their granted permissions.



\### CloudTrail Analysis



CloudTrail events are analyzed to determine which AWS API operations are actually being used during the configured analysis period.



The CloudTrail processing pipeline is designed to handle different AWS identity types, including IAM users and assumed roles.



\### Resource Analysis



Observed API activity can be associated with AWS resources.



The project currently includes resource extraction and ARN generation capabilities for supported AWS services and resource types.



\### Least-Privilege Recommendations



The recommendation engine analyzes the relationship between granted permissions and observed activity.



The resulting recommendations can contain:



\- AWS actions

\- Resource references

\- Allow effects

\- Wildcard handling

\- Optimized policy statements



\### Policy Validation



Generated policies can be processed through validation components before being presented as recommendations.



\### Reports and Output



The analyzer contains output components for presenting analysis results and generated policies.



\## Architecture



The project is organized into independent modules with a focus on separation of responsibilities.



Major areas include:



```text

awspa/

├── arn/

├── cloudtrail/

├── diagnostics/

├── engine/

├── iam/

├── knowledge/

├── recommendations/

├── report/

├── resource/

├── rules/

├── validator/

└── ...
