import sys, os
sys.path.append(os.path.abspath('langs/flux'))
from lexer import lex, Token

def test_simple_expression():
    code = 'a = 12 + 34\n'
    toks = lex(code)
    types = [t.type for t in toks]
    assert types == ['ID', 'ASSIGN', 'NUMBER', 'PLUS', 'NUMBER']
