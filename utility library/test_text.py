import pytest

from utilkit import slugify, truncate, word_count


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_accents_and_separator():
    assert slugify("Crème Brûlée", separator="_") == "creme_brulee"


def test_slugify_empty():
    assert slugify("!!!") == ""


def test_truncate_short_value_unchanged():
    assert truncate("hi", 5) == "hi"


def test_truncate_long_value():
    assert truncate("abcdefghij", 8) == "abcde..."


def test_truncate_rejects_tiny_length():
    with pytest.raises(ValueError):
        truncate("abcdef", 2)


def test_word_count():
    assert word_count("  one two   three ") == 3
