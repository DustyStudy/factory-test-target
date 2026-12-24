import pytest

from greet import farewell, greet, repeat_text, reverse_words, shout, truncate, whisper


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


def test_farewell():
    assert farewell("Ada") == "Goodbye, Ada!"


def test_shout():
    assert shout("hi") == "HI!"


def test_whisper():
    assert whisper("HI") == "hi..."


def test_reverse_words():
    assert reverse_words("one two three") == "three two one"
    assert reverse_words("solo") == "solo"


def test_repeat_text():
    assert repeat_text("ab", 3) == "ababab"
    assert repeat_text("x", 0) == ""


def test_truncate():
    assert truncate("hello", 5) == "hello"
    assert truncate("hello world", 8) == "hello..."
    assert truncate("hello", 3) == "..."
    with pytest.raises(ValueError):
        truncate("hello", 2)
