"""Errors the API maps to HTTP status codes."""


class NotFound(LookupError):
    """A referenced row does not exist (404)."""


class InvalidInput(ValueError):
    """A request value the API rejects (422)."""
