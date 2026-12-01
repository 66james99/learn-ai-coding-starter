---
name: create-test-program
description: Add a runnable SlopLang example and an exact-output test for a language feature
---

# Create test program

Given a language feature, follow these steps.

1. Read `docs/spec.md` and find the section that defines the feature. Use its terminology and confirm the expected output format and any error behavior. Do not guess at behavior the spec does not describe.

2. Write a minimal example at `examples/<feature>.slop`, using a short snake_case name for the feature:
   - Start with an em dash (`—`) comment saying what the example demonstrates.
   - Exercise the feature directly and keep the program focused on it.
   - Print each result with `hallucinate(...)✨` so the output is observable.
   - Use SlopLang syntax: smart quotes `“ ”`, em dash `—` comments, and `✨` statement terminators.
   - The example must exit with status 0, print at least one line, and write nothing to stderr.

3. Add an exact-output test to `tests/test_example_outputs.py`. If the file does not exist, create it with this harness:

   ```python
   from pathlib import Path

   from sloperator.runner import run_source

   EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


   def run_example(name: str) -> str:
       result = run_source((EXAMPLES / f"{name}.slop").read_text(encoding="utf-8"))
       assert result.stderr == "", result.stderr
       assert result.exit_code == 0
       return result.stdout
   ```

   Then append one test per example:

   ```python
   def test_<feature>_output():
       assert run_example("<feature>") == "<exact stdout, including the trailing newline>\n"
   ```

   Assert the complete stdout exactly; do not use substring, prefix, or `in` checks. Remember the spec's formatting: numbers print as base-10 digits, strings without quotes, booleans as `✅`/`❌`, nil as `nil`, and functions as `<clanker name>`. Use `\n` escapes in the expected string.

4. Run `uv run ruff format`, then `uv run pytest tests/test_example_outputs.py -q`, then the full suite with `uv run pytest -q`. Confirm the new test fails when the example's output changes and passes with the correct example.
