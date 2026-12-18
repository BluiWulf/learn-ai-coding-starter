# Parser Conventions

## One method per grammar rule

Each rule in the grammar in `docs/spec.md` gets its own method on `Parser`, named after the
rule (`logic_or`, `logic_and`, `equality`, `comparison`, `term`, `factor`, `unary`, `call`,
`primary`, `block`, `if_stmt`, `while_stmt`, ...). Don't inline a rule's body into its caller
or merge two rules into one method.

- A rule that is a single alternative of another may delegate (`expression` → `logic_or`).
- A rule that only wraps another rule with no extra logic should not exist; call the inner
  rule directly.
- Keep the method order matching the grammar's precedence order, lowest to highest.

## Syntax errors must say what was found

Never raise `SlopSyntaxError` with a bare message. Route every syntax error through
`self.error(token, message)`, which appends `, found '<lexeme>'` or `, but reached end of file`:

```python
raise self.error(self.peek(), "expected ')' after arguments")
# SlopLang syntax error at line 1: expected ')' after arguments, found '✨'
```

- Use `self.expect(type, message)` for "I need this token next" — it already calls `error`.
- The message describes what was *expected*; `error` adds what was *found*. Don't repeat the
  found token in the message.
- For errors not tied to a missing token (duplicate parameter, `ship` outside a clanker,
  `clanker` nested in a block), still pass the offending token to `self.error` so the
  `found '...'` suffix is consistent.
- Tests assert these strings verbatim; see `tests/test_parser.py` and `tests/test_errors.py`.
