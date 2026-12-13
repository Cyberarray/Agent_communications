import sys
import re

def parse(tokens):
    if not tokens:
        raise SyntaxError("Unexpected EOF")
    token = tokens.pop(0)
    if token == '(':
        L = []
        while tokens[0] != ')':
            L.append(parse(tokens))
        tokens.pop(0)
        return L
    else:
        return token

if __name__ == "__main__":
    # Simple test
    tokens = ['(', 'add', '1', '2', ')']
    print(parse(tokens))
