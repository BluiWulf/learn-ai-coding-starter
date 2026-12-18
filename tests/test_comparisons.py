import pytest

from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal
from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def only_expression(source: str):
    (statement,) = parse(tokenize(source))
    assert isinstance(statement, ExprStmt)
    return statement.expression


def test_equality_binds_looser_than_comparison():
    expr = only_expression("1 < 2 == ✅✨")

    assert isinstance(expr, Binary)
    assert expr.operator.type is TokenType.EQUAL_EQUAL
    assert isinstance(expr.left, Binary)
    assert expr.left.operator.type is TokenType.LESS
    assert isinstance(expr.right, Literal) and expr.right.value is True


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1 < 2 == ✅", "✅"),
        ("1 < 2 == ❌", "❌"),
        ("1 > 2 == ❌", "✅"),
        ("1 <= 1 != ❌", "✅"),
        ("2 >= 3 == ✅", "❌"),
    ],
)
def test_comparison_evaluates_before_equality(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"
