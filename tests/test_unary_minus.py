"""Regression tests for unary minus rejecting boolean operands.

In Python ``bool`` is a subclass of ``int``, so a naive ``isinstance(value, int)``
check would happily accept ``✅``/``❌`` and evaluate ``-✅`` to ``-1``. The
evaluator must reject booleans with a runtime type error instead.
"""

import pytest

from sloperator.runner import run_source


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr.rstrip("\n")


@pytest.mark.parametrize("literal", ["✅", "❌"])
def test_unary_minus_rejects_boolean_literals(literal: str):
    assert fails(f"hallucinate(-{literal})✨") == (
        "SlopLang runtime error at line 1: operand of unary '-' must be a number, got boolean"
    )


def test_unary_minus_rejects_boolean_variables():
    source = """slop flag = ✅✨
hallucinate(-flag)✨"""
    assert fails(source) == (
        "SlopLang runtime error at line 2: operand of unary '-' must be a number, got boolean"
    )


def test_unary_minus_rejects_boolean_results_of_comparisons():
    assert fails("hallucinate(-(1 < 2))✨") == (
        "SlopLang runtime error at line 1: operand of unary '-' must be a number, got boolean"
    )


def test_unary_minus_still_negates_numbers():
    result = run_source("hallucinate(-42)✨")
    assert result.stderr == ""
    assert result.stdout == "-42\n"
