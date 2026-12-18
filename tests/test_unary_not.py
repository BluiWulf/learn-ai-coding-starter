"""Tests for the unary ``!`` (not) operator.

``!`` flips a boolean, so ``!!`` flips it back. It is boolean-only: numbers,
strings, and nil are runtime type errors, never truthiness.
"""

import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr.rstrip("\n")


def test_not_flips_booleans():
    assert run("hallucinate(!✅, !❌, !!✅)✨") == "❌ ✅ ✅\n"


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("!✅", "❌"),
        ("!❌", "✅"),
        ("!!✅", "✅"),
        ("!!❌", "❌"),
        ("!!!✅", "❌"),
        ("!(1 < 2)", "❌"),
        ("!(1 > 2)", "✅"),
        ("!✅ == ❌", "✅"),
    ],
)
def test_not_evaluates(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"


def test_not_works_on_variables():
    source = """slop flag = ✅✨
hallucinate(!flag)✨"""
    assert run(source) == "❌\n"


@pytest.mark.parametrize(
    ("expression", "type_name"),
    [
        ("!1", "number"),
        ("!0", "number"),
        ("!“slop”", "string"),
        ("!“”", "string"),
    ],
)
def test_not_rejects_non_booleans(expression: str, type_name: str):
    assert fails(f"hallucinate({expression})✨") == (
        f"SlopLang runtime error at line 1: operand of unary '!' must be a boolean, got {type_name}"
    )


def test_not_rejects_nil():
    source = """clanker nothing() { }
hallucinate(!nothing())✨"""
    assert fails(source) == (
        "SlopLang runtime error at line 2: operand of unary '!' must be a boolean, got nil"
    )
