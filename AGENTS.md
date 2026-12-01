# Sloperator

Sloperator is a tree-walking interpreter for SlopLang. Language behavior — syntax, semantics, values, and error messages — is defined in [docs/spec.md](docs/spec.md); check it before changing behavior.

## Project layout

- `sloperator.py` — CLI entry point: `uv run sloperator.py [--check] <file.slop>`.
- `sloperator/runner.py` — ties tokenizing, parsing, and evaluation together.
- `sloperator/lexer/` — source scanning in `scanner.py`, token definitions in `tokens.py`.
- `sloperator/parser/` — grammar methods in `parser.py`, AST nodes in `ast.py`; local conventions are in `sloperator/parser/AGENTS.md`.
- `sloperator/evaluator/` — the interpreter, scopes, and runtime values.
- `tests/` — pytest suite; `examples/` — runnable `.slop` programs that are all executed by the tests.

## Validation

Run all four from the project root:

1. `uv run pytest`
2. `uv run ruff check`
3. `uv run ruff format --check`
4. `uv run ty check`

After any code change, run `uv run ruff format` before the checks above.

Report failures before proposing fixes.

Run `uv run pytest tests/test_comparisons.py` for the comparison/operator-precedence tests.

## Regression tests

Add a regression test whenever you fix a bug or change observable behavior, including lexer errors, parser error messages, precedence, and runtime errors. Reproduce the original failure in the test so it fails before the fix and passes after; place it in the matching `tests/test_*.py` file. Add or update an `examples/*.slop` program when the behavior is best demonstrated end to end — every example must exit cleanly, print something, and write nothing to stderr.
