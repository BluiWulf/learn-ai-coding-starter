---
name: create-test-program
description: Given a SlopLang language feature, write an example program in examples/ and an exact-output test for it in tests/test_example_outputs.py
---

# Create Test Program

Given a language feature (for example "unary `!`", "`ralph` loops", or "string escapes"),
produce a runnable example program plus a test that pins its exact output.

## Steps

1. **Read the spec.** Read `docs/spec.md` and find the section covering the feature. Do not
   infer behavior from the interpreter source — the spec is the source of truth for syntax,
   values, operators, precedence, and error formats. Note the exact syntax (smart quotes
   `“ ”`, em dash comments `—`, sparkle terminators `✨`, `✅`/`❌` booleans).

2. **Write the example.** Create `examples/<feature>.slop` (lowercase, hyphenated, e.g.
   `unary-not.slop`). Requirements:
   - Start with a `—` comment naming the feature.
   - Use real emoji and smart quotes, never straight quotes.
   - Every statement ends with `✨`; blocks do not.
   - Keep it focused on the feature, but exercise the interesting cases (edge values,
     precedence, short-circuiting, shadowing, etc. as relevant).
   - It must print something and exit 0 — `tests/test_examples.py` runs every example.

3. **Run it.** Execute the example to capture its real output:

   ```bash
   uv run sloperator.py examples/<feature>.slop
   ```

   Read the output carefully and confirm it matches what the spec says it should be. If it
   does not, stop and report the discrepancy instead of encoding buggy output in a test.

4. **Add the exact-output test.** Add a test to `tests/test_example_outputs.py` (create the
   file if it does not exist) that reads the example and asserts the full stdout verbatim:

   ```python
   """Exact expected output for each program in examples/."""

   from pathlib import Path

   import pytest

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


   @pytest.mark.parametrize(
       ("name", "expected"),
       [
           ("<feature>", "<exact stdout, including trailing newline>"),
       ],
   )
   def test_example_output(name: str, expected: str):
       source = (EXAMPLES / f"{name}.slop").read_text(encoding="utf-8")
       result = run_source(source)
       assert result.stderr == ""
       assert result.exit_code == 0
       assert result.stdout == expected
   ```

   Append a new `("<feature>", "...")` row rather than adding a separate test function.
   Write the expected string with real emoji and smart quotes, and include the trailing
   `\n` from `hallucinate`.

5. **Validate.** Run the `validate` skill (pytest, `ruff format --check`, `ruff check`,
   `ty check`) and report results. Run `uv run ruff format` first if formatting fails.

## Notes

- `tests/test_examples.py` already checks that every example runs cleanly; this skill adds
  the stronger guarantee that the output is exactly right.
- Error text is asserted verbatim elsewhere, so if the feature is about errors, keep the
  example a successful program and put error assertions in the stage-specific test file
  instead.
