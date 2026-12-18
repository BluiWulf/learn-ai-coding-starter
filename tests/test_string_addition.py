"""Tests for string addition (``+`` concatenation).

Empty strings concatenate cleanly in either position, and multi-byte Unicode
survives concatenation and printing intact.
"""

import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("“” + “slop”", "slop"),
        ("“slop” + “”", "slop"),
        ("“” + “”", ""),
        ("“café” + “✨”", "café✨"),
    ],
)
def test_string_concatenation_handles_empty_and_unicode(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"
