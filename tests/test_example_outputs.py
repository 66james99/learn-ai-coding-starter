from pathlib import Path

from sloperator.runner import run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def run_example(name: str) -> str:
    result = run_source((EXAMPLES / f"{name}.slop").read_text(encoding="utf-8"))
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def test_equality_output():
    assert run_example("equality") == "✅\n✅\n❌\n✅\n✅\n❌\n✅\n❌\n✅\n"


def test_short_circuit_output():
    assert run_example("short-circuit") == "❌\n✅\n"
