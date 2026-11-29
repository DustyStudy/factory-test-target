"""Username helpers."""


def normalize_username(username: str) -> str:
    """Return username without surrounding whitespace and in lower case."""
    return username.strip().lower()
