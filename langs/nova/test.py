from lexer import tokenize
tokens = list(tokenize("(add 1 2)"))
assert tokens == [('LPAREN', '('), ('SYMBOL', 'add'), ('NUMBER', '1'), ('NUMBER', '2'), ('RPAREN', ')')]
print("Lexer test passed")
