from sloperator.runner import run_source


def test_call_is_evaluated_when_used_as_a_call_argument():
    source = """clanker double(n) {
    ship n * 2✨
}
clanker add(a, b) {
    ship a + b✨
}
hallucinate(add(double(3), 4))✨"""

    result = run_source(source)

    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == "10\n"
