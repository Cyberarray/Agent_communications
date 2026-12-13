from lexer import tokenize
assert tokenize("(add 1 2)") == ["(", "add", "1", "2", ")"]
print("Lexer test passed")
