from lexer import tokenize
tokens = tokenize("LOAD %1 10")
assert len(tokens) == 3
assert tokens[0] == ('OPCODE', 'LOAD')
assert tokens[1] == ('REGISTER', '%1')
assert tokens[2] == ('CONSTANT', '10')
print("Lexer tests passed")
