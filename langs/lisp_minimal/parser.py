import re
from lexer import tokenize

def parse(tokens):
    if not tokens:
        raise SyntaxError('unexpected EOF')
    token = tokens.pop(0)
    if token == '(':
        L = []
        while tokens[0] != ')':
            L.append(parse(tokens))
        tokens.pop(0)
        return L
    elif token == ')':
        raise SyntaxError('unexpected )')
    else:
        return token

def parse_program(code):
    return parse(['('] + tokenize(code) + [')'])
