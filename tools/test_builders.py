from awspa.arn.builders.bootstrap import create_registry

registry = create_registry()

tests = [
    ("ec2.instance", "i-1234567890"),
    ("lambda.function", "my-function"),
    ("logs.log-group", "/aws/lambda/test"),
    ("sns.topic", "orders"),
    ("sqs.queue", "orders"),
    ("dynamodb.table", "Users"),
]

for builder_name, identifier in tests:

    builder = registry.get(builder_name)

    if builder is None:
        print(f"{builder_name:25} -> NOT REGISTERED")
        continue

    arn = builder(
        region="sa-east-1",
        account_id="123456789012",
        identifier=identifier,
    )

    print(f"{builder_name:25} -> {arn}")
