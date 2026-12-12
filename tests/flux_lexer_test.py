import sys, os
sys.path.append('langs/flux')
from lexer import Lexer

def test_simple():
    src = 'if count >= 100 { return "done"; } // comment'
    lex = Lexer(src)
    types = [t[0] for t in lex]
    expected = ['KEYWORD','IDENT','OP','NUMBER','LBRACE','KEYWORD','STRING','SEMICOLON','RBRACE']
    assert types == expected, f'Got {types}'

if __name__ == '__main__':
    test_simple()
    print('PASS')
