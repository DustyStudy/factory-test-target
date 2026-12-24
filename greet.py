"""Small helpers used to test the issue factory."""


def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


def shout(text: str) -> str:
    return f"{text.upper()}!"


def whisper(text: str) -> str:
    return f"{text.lower()}..."


def reverse_words(text: str) -> str:
    return " ".join(reversed(text.split()))


def repeat_text(text: str, times: int) -> str:
    return text * times


def truncate(text: str, limit: int) -> str:
    """Shorten text to at most limit characters, ending in "..." when it was cut."""
    if limit < 3:
        raise ValueError("limit must be at least 3")
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."
