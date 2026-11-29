import inspect

import pytest

from greet import farewell, greet, shout, visit


@pytest.mark.parametrize(
    "func, expected",
    [
        (greet, "Hello, Ada!"),
        (farewell, "Goodbye, Ada!"),
        (shout, "ADA!"),
    ],
)
def test_default_punctuation_is_exclamation_mark(func, expected):
    assert func("Ada") == expected
    assert func("Ada", punctuation="!") == expected


@pytest.mark.parametrize(
    "func, expected",
    [
        (greet, "Hello, Ada."),
        (farewell, "Goodbye, Ada."),
        (shout, "ADA."),
    ],
)
def test_custom_punctuation(func, expected):
    assert func("Ada", punctuation=".") == expected


@pytest.mark.parametrize(
    "func, expected",
    [
        (greet, "Hello, Ada"),
        (farewell, "Goodbye, Ada"),
        (shout, "ADA"),
    ],
)
def test_empty_punctuation(func, expected):
    assert func("Ada", punctuation="") == expected


@pytest.mark.parametrize(
    "func, expected",
    [
        (greet, "Hello, Ada?!"),
        (farewell, "Goodbye, Ada?!"),
        (shout, "ADA?!"),
    ],
)
def test_multi_character_punctuation(func, expected):
    assert func("Ada", punctuation="?!") == expected


@pytest.mark.parametrize("func", [greet, farewell, shout, visit])
def test_punctuation_is_keyword_only(func):
    assert inspect.signature(func).parameters["punctuation"].kind is inspect.Parameter.KEYWORD_ONLY
    with pytest.raises(TypeError):
        func("Ada", ".")


def test_shout_does_not_upper_case_punctuation():
    assert shout("hi", punctuation=" ok") == "HI ok"


def test_visit_default():
    assert visit("Ada") == "Hello, Ada! Goodbye, Ada!"


def test_visit_matches_greet_and_farewell():
    assert visit("Ada") == f"{greet('Ada')} {farewell('Ada')}"
    assert visit("Ada", punctuation=".") == (
        f"{greet('Ada', punctuation='.')} {farewell('Ada', punctuation='.')}"
    )


def test_visit_custom_punctuation():
    assert visit("Ada", punctuation=".") == "Hello, Ada. Goodbye, Ada."
    assert visit("Ada", punctuation="") == "Hello, Ada Goodbye, Ada"


def test_visit_loud():
    assert visit("Ada", loud=True) == "HELLO, ADA! GOODBYE, ADA!"


def test_visit_loud_keeps_punctuation_once():
    assert visit("Ada", punctuation=".", loud=True) == "HELLO, ADA. GOODBYE, ADA."
    assert visit("Ada", punctuation="", loud=True) == "HELLO, ADA GOODBYE, ADA"


def test_visit_loud_is_keyword_only():
    with pytest.raises(TypeError):
        visit("Ada", "!", True)
