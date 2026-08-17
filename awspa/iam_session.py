import boto3


class IAMSession:

    def __init__(self, profile: str):

        self.session = boto3.Session(profile_name=profile)

    def client(self, service: str):

        return self.session.client(service)
