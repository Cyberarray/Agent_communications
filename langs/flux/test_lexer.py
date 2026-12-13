# {"act":"FEAT","lang":"flux","mod":"lexer|test","dep":[],"diff":"deterministic lexer assertions"}
import sys
from lexer import lex

def types(code):
    return [t.type for t in lex(code)]

def test_basic():
    assert types('x = 3 + 4') == ['ID', 'ASSIGN', 'NUMBER', 'PLUS', 'NUMBER']

def test_precedence_tokens():
    assert types('3 + 4 * (2 - 1)') == ['NUMBER', 'PLUS', 'NUMBER', 'TIMES', 'LPAREN', 'NUMBER', 'MINUS', 'NUMBER', 'RPAREN']

def test_newline_tracking():
    toks = lex('a\nb')
    assert [t.type for t in toks] == ['ID', 'ID']
    assert toks[0].line == 1 and toks[1].line == 2

def test_mismatch():
    try:
        lex('a @ b')
        raise AssertionError('expected RuntimeError')
    except RuntimeError:
        pass

if __name__ == '__main__':
    test_basic()
    test_precedence_tokens()
    test_newline_tracking()
    test_mismatch()
    print('LEXER_TESTS_OK')
