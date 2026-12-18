"""Regression tests for the generic unexpected-character path in the scanner.

`scanner.py:115` raises ``f"unexpected character '{ch}'"`` for any character
that is not otherwise recognized. `tests/test_lexer.py` only exercises that
raise site with ``@``, so a regression that special-cased one of the other
characters (or dropped the character from the message) would go unnoticed.
These tests pin the behavior for a spread of characters that must all reach
the same raise site.
"""

import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


@pytest.mark.parametrize("ch", ["#", "$", "%", "^", "~", "?", "\\", "[", "]", ":"])
def test_unexpected_character_reports_the_character(ch: str):
    with pytest.raises(LexicalError) as info:
        tokenize(f"a {ch} b")

    assert info.value.line == 1
    assert info.value.message == f"unexpected character '{ch}'"
    assert str(info.value) == f"SlopLang lexical error at line 1: unexpected character '{ch}'"


@pytest.mark.parametrize("ch", ["#", "$", "%", "^", "~", "?", "\\", "[", "]", ":"])
def test_unexpected_character_reports_the_correct_line(ch: str):
    with pytest.raises(LexicalError) as info:
        tokenize(f"slop x = 1✨\n{ch}")

    assert info.value.line == 2
    assert info.value.message == f"unexpected character '{ch}'"
