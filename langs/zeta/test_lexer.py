from lexer import tokenize
tokens = tokenize("x := 10")
assert tokens == [('ID', 'x'), ('ASSIGN', ':='), ('NUMBER', '10')]
print("Lexer tests passed")
