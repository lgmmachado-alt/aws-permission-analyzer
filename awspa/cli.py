from awspa.application.permission_analyzer import PermissionAnalyzer


def main():

    analyzer = PermissionAnalyzer(
        profile="default",
        region="sa-east-1",
        bucket="cloudtrail-bucket",
    )

    keys = [
        "AWSLogs/.../CloudTrail/file1.json.gz",
    ]

    policy = analyzer.run(keys)

    print(policy)


if __name__ == "__main__":
    main()
