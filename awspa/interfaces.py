from __future__ import annotations

from abc import ABC, abstractmethod

from .permission_models import PermissionUsage


class UsageProvider(ABC):

    @abstractmethod
    def get_usage(self, action: str) -> PermissionUsage:
        pass


class PermissionProvider(ABC):

    @abstractmethod
    def get_permissions(self) -> list[str]:
        pass
