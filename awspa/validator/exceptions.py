class ValidationError(Exception):
    """Base validation exception."""


class LocalValidationError(ValidationError):
    """Raised during local validation."""


class AWSValidationError(ValidationError):
    """Raised during AWS validation."""
