class EC2Arn:
    """
    Helper for building EC2 ARNs.
    """

    @staticmethod
    def instance(
        region: str,
        account_id: str,
        instance_id: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"instance/{instance_id}"
        )

    @staticmethod
    def image(
        region: str,
        account_id: str,
        image_id: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"image/{image_id}"
        )

    @staticmethod
    def subnet(
        region: str,
        account_id: str,
        subnet_id: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"subnet/{subnet_id}"
        )

    @staticmethod
    def security_group(
        region: str,
        account_id: str,
        security_group_id: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"security-group/{security_group_id}"
        )

    @staticmethod
    def volume(
        region: str,
        account_id: str,
        volume_id: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"volume/{volume_id}"
        )

    @staticmethod
    def snapshot(
        region: str,
        account_id: str,
        snapshot_id: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"snapshot/{snapshot_id}"
        )

    @staticmethod
    def vpc(
        region: str,
        account_id: str,
        vpc_id: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"vpc/{vpc_id}"
        )

    @staticmethod
    def elastic_ip(
        region: str,
        account_id: str,
        identifier: str,
    ) -> str:
        return (
            f"arn:aws:ec2:{region}:{account_id}:"
            f"elastic-ip/{identifier}"
        )

    BUILDERS = {
        "ec2.instance": instance,
        "ec2.image": image,
        "ec2.volume": volume,
        "ec2.snapshot": snapshot,
        "ec2.subnet": subnet,
        "ec2.vpc": vpc,
        "ec2.security-group": security_group,
        "ec2.elastic-ip": elastic_ip,
    }
