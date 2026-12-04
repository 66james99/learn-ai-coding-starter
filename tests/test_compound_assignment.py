from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr.rstrip("\n")


def test_plus_equal_adds_the_right_hand_expression():
    source = "slop n = 2✨\nn += 3 * 4✨\nhallucinate(n)✨\n"
    assert run(source) == "14\n"


def test_plus_equal_accumulates_across_statements():
    source = "slop n = 1✨\nn += 2✨\nn += 3✨\nhallucinate(n)✨\n"
    assert run(source) == "6\n"


def test_plus_equal_concatenates_strings():
    source = "slop greeting = “hello”✨\ngreeting += “ world”✨\nhallucinate(greeting)✨\n"
    assert run(source) == "hello world\n"


def test_plus_equal_updates_the_nearest_enclosing_scope():
    source = (
        "slop score = 1✨\n"
        "{\n"
        "    slop score = 2✨\n"
        "    {\n"
        "        score += 3✨\n"
        "    }\n"
        "    hallucinate(score)✨\n"
        "}\n"
        "hallucinate(score)✨\n"
    )
    assert run(source) == "5\n1\n"


def test_plus_equal_rejects_mixed_operand_types():
    source = "slop n = 1✨\nn += “one”✨\n"
    assert fails(source) == (
        "SlopLang runtime error at line 2: operands of '+=' must both be numbers "
        "or both be strings, got number and string"
    )


def test_plus_equal_on_undefined_name_is_a_runtime_error():
    assert (
        fails("missing += 1✨") == "SlopLang runtime error at line 1: undefined variable 'missing'"
    )


def test_plus_equal_on_loadbearing_is_a_runtime_error():
    source = "loadbearing LIMIT = 100✨\nLIMIT += 1✨\n"
    assert fails(source) == (
        "SlopLang runtime error at line 2: cannot assign to loadbearing 'LIMIT'"
    )
