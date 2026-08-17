# AWS Permission Analyzer

AWS Permission Analyzer is a Python-based tool designed to analyze AWS IAM permissions against CloudTrail activity and generate least-privilege policy recommendations.

## Overview

The analyzer combines information from AWS IAM, AWS CloudTrail, AWS resource activity, IAM policies, resource and ARN analysis, least-privilege recommendation logic, and policy validation and optimization.

The goal is to help identify excessive IAM permissions and provide a practical starting point for least-privilege policies.

## Main Capabilities

### IAM Analysis

The project can retrieve and analyze IAM identities and their granted permissions.

### CloudTrail Analysis

CloudTrail events are analyzed to determine which AWS API operations are actually being used during the configured analysis period.

The CloudTrail processing pipeline is designed to handle different AWS identity types, including IAM users and assumed roles.

### Resource Analysis

Observed API activity can be associated with AWS resources.

The project currently includes resource extraction and ARN generation capabilities for supported AWS services and resource types.

### Least-Privilege Recommendations

The recommendation engine analyzes the relationship between granted permissions and observed activity.

The resulting recommendations can contain:

- AWS actions
- Resource references
- Allow effects
- Wildcard handling
- Optimized policy statements

### Policy Validation

Generated policies can be processed through validation components before being presented as recommendations.

### Reports and Output

The analyzer contains output components for presenting analysis results and generated policies.

## Architecture

The project is organized into independent modules with a focus on separation of responsibilities.

Major areas include:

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

The main analysis flow is:

AWS IAM
  |
  v
IAM Identity / Policies
  |
  v
CloudTrail
  |
  v
Activity Analysis
  |
  v
Resource Extraction
  |
  v
Permission Analysis
  |
  v
Recommendation Engine
  |
  v
Policy Validation
  |
  v
Reports / Policy Output

## Requirements

The project requires:

- Python 3.10+
- AWS credentials with permissions required by the selected analysis
- AWS CLI configuration when using an AWS CLI profile

Install the Python dependencies with:

pip install -r requirements.txt

## AWS Credentials

The analyzer uses the AWS SDK and AWS CLI credential configuration.

Configure credentials using the standard AWS mechanisms:

aws configure

Or use an existing AWS CLI profile:

aws configure --profile my-profile

Verify the credentials:

aws sts get-caller-identity --profile my-profile

Never commit AWS credentials, access keys, session tokens, or other secrets to the repository.

## Running the Analyzer

The main entry point is:

python analyzer.py --identity <IAM_USERNAME> --profile <AWS_PROFILE>

Example:

python analyzer.py --identity my-user --profile my-profile

The analyzer retrieves the identity, evaluates its permissions, analyzes CloudTrail activity, and generates the corresponding analysis and recommendation outputs.

## Testing

The currently validated core test suite can be executed with:

python -m pytest tests\resource tests\engine awspa\iam\generator\tests -q

The expected result for the currently validated suite is:

97 passed

The repository also contains additional tests covering other project components.

## CloudTrail Analysis

CloudTrail is used as the source of observed AWS API activity.

The analysis associates CloudTrail events with the identity being evaluated and extracts relevant information such as:

- AWS service
- API operation
- Region
- Account
- Identity information
- Resource information

The project includes support for analyzing assumed-role activity through CloudTrail session information.

## Least Privilege

The central objective of the project is to reduce unnecessary IAM permissions.

The general analysis model is:

Granted Permissions
        |
        v
Observed CloudTrail Activity
        |
        v
Used Permissions
        |
        v
Resource Analysis
        |
        v
Least-Privilege Recommendation

The generated recommendation should be treated as an analysis result and should be reviewed before being deployed to production.

## Security Considerations

This project processes AWS identity and authorization information.

Users should:

- Never commit AWS access keys.
- Never commit AWS session tokens.
- Never commit passwords or secrets.
- Avoid committing real AWS account information when creating test fixtures.
- Use synthetic data for tests whenever possible.
- Review generated IAM policies before deployment.
- Follow the principle of least privilege for the AWS credentials used to run the analyzer.

Sensitive configuration files should remain outside version control.

## Project Status

This project is under active development.

The architecture and individual components are evolving as additional AWS services, resource types, CloudTrail scenarios, and policy-generation capabilities are implemented.

The current test suite validates the core resource extraction, engine, and IAM generator components.

## Roadmap

Potential areas of continued development include:

- Additional AWS resource types
- Additional AWS services
- Improved CloudTrail processing
- Cross-account identity correlation
- Expanded policy optimization
- Additional policy validation rules
- Performance improvements for large CloudTrail datasets
- Additional reporting capabilities
- Broader automated test coverage

## Contributing

Contributions, issues, and suggestions are welcome.

When contributing:

1. Keep modules focused on a single responsibility.
2. Avoid introducing unnecessary dependencies.
3. Add tests for new functionality.
4. Do not commit credentials or sensitive information.
5. Keep changes focused and reviewable.

## License

License information will be added as the project's open-source licensing model is finalized.