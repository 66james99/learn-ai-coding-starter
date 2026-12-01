import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


def test_lexical_error_after_comment_reports_next_line():
    """A comment consumes its newline, so errors on the next line must report line 2."""
    with pytest.raises(LexicalError) as info:
        tokenize("— comment\n$")
    assert info.value.line == 2
    assert info.value.message == "unexpected character '$'"
    assert str(info.value) == "SlopLang lexical error at line 2: unexpected character '$'"


def test_tokens_after_comment_report_next_line():
    tokens = tokenize("— comment\nx✨")
    assert [(token.lexeme, token.line) for token in tokens] == [
        ("x", 2),
        ("✨", 2),
        ("", 2),
    ]
