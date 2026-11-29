"""Small helpers used to test the issue factory."""


def greet(name: str, *, punctuation: str = "!") -> str:
    """Return a greeting for name, ending in punctuation."""
    return f"Hello, {name}{punctuation}"


def farewell(name: str, *, punctuation: str = "!") -> str:
    """Return a farewell for name, ending in punctuation."""
    return f"Goodbye, {name}{punctuation}"


def shout(text: str, *, punctuation: str = "!") -> str:
    """Return text in upper case, ending in punctuation."""
    return f"{text.upper()}{punctuation}"


def whisper(text: str) -> str:
    return f"{text.lower()}..."


def reverse_words(text: str) -> str:
    return " ".join(reversed(text.split()))


def repeat_text(text: str, times: int) -> str:
    return text * times


def visit(name: str, *, punctuation: str = "!", loud: bool = False) -> str:
    """Return a greeting and a farewell for name as one line.

    Both sentences end in punctuation. With loud=True both are upper-cased.
    """
    sentences = [
        greet(name, punctuation=punctuation),
        farewell(name, punctuation=punctuation),
    ]
    if loud:
        # The sentences already end in punctuation, so shout must not add its own.
        sentences = [shout(sentence, punctuation="") for sentence in sentences]
    return " ".join(sentences)
