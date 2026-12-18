# Sloperator

A tree-walking interpreter for [SlopLang](docs/spec.md), written in Python.

## Usage

```bash
uv run sloperator.py path/to/program.slop   # run a program
uv run sloperator.py --check program.slop   # check syntax only
uv run playground/server.py                 # playground at http://localhost:8080
```

## Validation

```bash
uv run pytest              # tests
uv run ruff format --check # formatting
uv run ruff check          # linting
uv run ty check            # type checking
```

## Language

See [docs/spec.md](docs/spec.md) for the full specification: syntax, the Slop
words, values, variables, control flow, and a worked example.

## Layout

| Path                    | What it is                                           |
| ----------------------- | ---------------------------------------------------- |
| `sloperator.py`         | Command-line entrypoint                              |
| `sloperator/lexer/`     | Source text to tokens                                |
| `sloperator/parser/`    | Tokens to AST (`ast.py` holds the node definitions)  |
| `sloperator/evaluator/` | Walks the AST: values, environments, the interpreter |
| `sloperator/runner.py`  | Runs source through all three stages                 |
| `docs/spec.md`          | The language specification                           |
| `examples/`             | Example programs                                     |
| `tests/`                | Pytest suite                                         |
| `playground/`           | Web server and editor page for running programs      |
