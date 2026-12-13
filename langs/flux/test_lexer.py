from lexer import tokenize
tokens = list(tokenize("x = 1 + 2 * 3"))
assert tokens == [('ID', 'x'), ('ASSIGN', '='), ('NUMBER', '1'), ('OP', '+'), ('NUMBER', '2'), ('OP', '*'), ('NUMBER', '3')]
print("Lexer tests passed")
