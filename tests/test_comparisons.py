from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def test_equality_binds_looser_than_comparison():
    # Parses as (1 < 2) == ✅, not 1 < (2 == ✅).
    assert run("hallucinate(1 < 2 == ✅)✨") == "✅\n"
