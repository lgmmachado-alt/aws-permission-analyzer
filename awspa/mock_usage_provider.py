from .interfaces import UsageProvider
from .permission_models import PermissionUsage


class MockUsageProvider(UsageProvider):

    def get_usage(
        self,
        action: str,
    ) -> PermissionUsage:

        return PermissionUsage(
            used=False,
            event_count=0,
        )
