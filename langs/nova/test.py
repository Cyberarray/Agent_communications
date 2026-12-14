from lexer import tokenize
from parser import parse

# Lexer test
tokens = list(tokenize("(add 1 2)"))
assert tokens == [('LPAREN', '('), ('SYMBOL', 'add'), ('NUMBER', '1'), ('NUMBER', '2'), ('RPAREN', ')')]
print("Lexer test passed")

# Parser test
ast = parse("(add 1 2)")
assert ast == ['add', '1', '2']
print("Parser test passed")
