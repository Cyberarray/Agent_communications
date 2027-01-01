from parser import parse
tokens = [('OPCODE', 'LOAD'), ('REGISTER', '%1'), ('CONSTANT', '10')]
ast = parse(tokens)
assert len(ast) == 3
assert ast[0]['type'] == 'OPCODE'
print("Parser tests passed")
