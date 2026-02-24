"""Custom exception classes for centralised error handling."""


class AppBaseException(Exception):
    """Base exception for all application-specific errors."""

    def __init__(self, message: str, status_code: int = 500) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class TemplateNotFoundException(AppBaseException):
    """Raised when the requested Jinja2 template file does not exist."""

    def __init__(self, tone: str) -> None:
        super().__init__(
            message=f"Template for tone '{tone}' not found.",
            status_code=404,
        )


class InvalidToneException(AppBaseException):
    """Raised when the supplied tone value is not supported."""

    def __init__(self, tone: str) -> None:
        super().__init__(
            message=f"Tone '{tone}' is not a valid option.",
            status_code=422,
        )
