# Sloperator

A tree-walking interpreter for [SlopLang](docs/spec.md), written in Python.

## Quickstart

```bash
uv run sloperator.py path/to/program.slop
uv run sloperator.py --check path/to/program.slop  # syntax check only
uv run playground/server.py                        # playground at :8080
```

## Validation

```bash
uv run pytest              # tests
uv run ruff format --check # formatting
uv run ruff check          # linting
uv run ty check            # type checking
```

## Example

```slop
clanker describe(count) {
    vibe count > 1 {
        ship “big slop”✨
    } nah {
        ship “small slop”✨
    }
}

loadbearing MAX = 3✨
slop count = 0✨
ralph count < MAX {
    hallucinate(describe(count))✨
    count = count + 1✨
}
```

Prints `small slop` twice, then `big slop`.

## Layout

`sloperator.py` is the CLI entrypoint; `sloperator/` holds the lexer, parser, and evaluator; `docs/spec.md` is the language specification; `examples/` and `tests/` hold sample programs and pytest cases; `playground/` contains the web server and editor.
