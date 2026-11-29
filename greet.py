"""Small helpers used to test the issue factory."""

import os
import subprocess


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


def render_template(template: str, name: str) -> str:
    """Return template with $NAME expanded to name by the shell."""
    result = subprocess.run(
        f'echo "{template}"',
        shell=True,
        capture_output=True,
        text=True,
        check=True,
        env={**os.environ, "NAME": name},
    )
    return result.stdout.strip()
