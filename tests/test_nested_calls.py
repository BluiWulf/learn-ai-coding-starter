"""Tests for using a call as an argument to another call.

The parser's ``call`` rule parses each argument with ``expression()``, so a
nested call such as ``hallucinate(add(1, 2))`` must parse as a ``Call`` whose
argument is itself a ``Call``. These tests pin that behavior end to end.
"""

from sloperator.lexer import tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Call, ExprStmt, Literal, Variable
from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


def test_call_as_argument_to_hallucinate():
    source = """clanker add(a, b) {
    ship a + b✨
}
hallucinate(add(1, 2))✨"""
    assert run(source) == "3\n"


def test_nested_calls_evaluate_innermost_first():
    source = """clanker add(a, b) {
    ship a + b✨
}
clanker double(n) {
    ship n * 2✨
}
hallucinate(double(add(1, 2)))✨"""
    assert run(source) == "6\n"


def test_nested_call_among_other_arguments():
    source = """clanker add(a, b) {
    ship a + b✨
}
hallucinate(“sum:”, add(1, 2), add(add(1, 2), 3))✨"""
    assert run(source) == "sum: 3 6\n"


def test_nested_call_parses_as_call_with_call_argument():
    (statement,) = parse(tokenize("hallucinate(add(1, 2))✨"))
    assert isinstance(statement, ExprStmt)

    outer = statement.expression
    assert isinstance(outer, Call)
    assert isinstance(outer.callee, Variable)
    assert outer.callee.name.lexeme == "hallucinate"

    (argument,) = outer.arguments
    assert isinstance(argument, Call)
    assert isinstance(argument.callee, Variable)
    assert argument.callee.name.lexeme == "add"
    assert [literal.value for literal in argument.arguments if isinstance(literal, Literal)] == [
        1,
        2,
    ]
