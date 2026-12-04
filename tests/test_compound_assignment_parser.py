import pytest

from sloperator.errors import SlopSyntaxError
from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Assign, Block, Literal


def parse_source(source: str):
    return parse(tokenize(source))


def test_plus_equal_tokenizes_as_one_token():
    assert [token.type for token in tokenize("+=")] == [TokenType.PLUS_EQUAL, TokenType.EOF]


def test_plus_equal_parses_as_an_assignment_statement():
    (statement,) = parse_source("score += 1✨")
    assert isinstance(statement, Assign)
    assert statement.name.lexeme == "score"
    assert statement.operator.type is TokenType.PLUS_EQUAL
    assert isinstance(statement.value, Literal) and statement.value.value == 1


def test_plus_equal_parses_inside_a_block():
    (block,) = parse_source("{ score += 1✨ }")
    assert isinstance(block, Block)
    (statement,) = block.statements
    assert isinstance(statement, Assign)
    assert statement.operator.type is TokenType.PLUS_EQUAL


def test_plus_equal_is_not_an_expression():
    with pytest.raises(SlopSyntaxError) as info:
        parse_source("hallucinate(score += 1)✨")
    assert info.value.message == "expected ')' after arguments, found '+='"
