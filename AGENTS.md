# Agent Notes

Sloperator: a tree-walking interpreter for SlopLang (`.slop`), Python 3.13, no runtime deps.

## Layout

| Path                    | What it is                                          |
| ----------------------- | --------------------------------------------------- |
| `sloperator.py`         | CLI entrypoint (`--check` = lex + parse only)       |
| `sloperator/lexer/`     | Source text to tokens                               |
| `sloperator/parser/`    | Tokens to AST (`ast.py` holds the node definitions) |
| `sloperator/evaluator/` | Walks the AST: values, environments, interpreter    |
| `sloperator/runner.py`  | Runs source through all three stages                |
| `sloperator/errors.py`  | `SlopError` hierarchy (`line` + `message`)          |
| `tests/`                | Pytest suite                                        |
| `examples/`             | Example `.slop` programs                            |
| `playground/`           | Web server and editor page                          |

`sloperator/parser/AGENTS.md` adds parser-specific conventions.

## Validation

After any code change, run the formatter first: `uv run ruff format`. Then run all four
from the project root, in this order:

1. `uv run pytest`
2. `uv run ruff format --check`
3. `uv run ruff check`
4. `uv run ty check`

Single test: `uv run pytest tests/test_evaluator.py::test_arithmetic -q`.

Comparison/equality precedence regression: `uv run pytest tests/test_comparisons.py -q`.

## When to add regression tests

Add a test whenever you fix a bug or change behavior — the fix is not done until a test
fails without it. Put it in the file matching the stage (`test_lexer*`, `test_parser`,
`test_evaluator`, `test_cli`, `test_errors`), or a new focused file for a specific
regression (e.g. `tests/test_unary_minus.py`).

- Drive the interpreter through `sloperator.runner.run_source(source) -> RunResult`
  (`stdout`, `stderr`, `exit_code`), not by importing internals. `tests/test_evaluator.py`
  has local `run()`/`fails()` helpers — reuse that pattern.
- Write SlopLang source inline with real emoji and smart quotes (`✨ ✅ ❌ “ ” —`).
- Error text is asserted verbatim, so changing a message breaks tests — update them together.
- `tests/test_examples.py` runs every `examples/*.slop` and requires non-empty stdout, so a
  new example must print something and exit 0.

## Language behavior

See [docs/spec.md](docs/spec.md) for syntax, the Slop words, values, operators, precedence,
the grammar, and error formats. Don't infer language behavior from the code alone.

## Boot.dev lessons

- Submit with `bootdev run -s <lesson-id>`; `bootdev submit <lesson-id>` is wrong.
- When the user says "submit", "run the submit command", "submit the lesson", or any
  variation of that, always run `bootdev run -s <lesson-id>`. Never run
  `bootdev submit <lesson-id>`, even if the user names that command explicitly.
- Lesson checks usually run one specific test file, so keep new regression tests in the
  file the lesson names.
