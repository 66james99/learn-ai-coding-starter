from sloperator.lexer import tokenize
from sloperator.lexer.tokens import TokenType
from sloperator.parser import parse
from sloperator.parser.ast import Binary, ExprStmt, Literal


def test_multiplication_binds_tighter_than_addition():
    (statement,) = parse(tokenize("1 + 2 * 3✨"))
    assert isinstance(statement, ExprStmt)

    expr = statement.expression
    assert isinstance(expr, Binary) and expr.operator.type is TokenType.PLUS
    assert isinstance(expr.left, Literal) and expr.left.value == 1

    right = expr.right
    assert isinstance(right, Binary) and right.operator.type is TokenType.STAR
    assert isinstance(right.left, Literal) and right.left.value == 2
    assert isinstance(right.right, Literal) and right.right.value == 3
