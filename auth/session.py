"""Fixture module on a security-owned path."""


def is_allowed(user: str) -> bool:
    return user == "fixture"
