from lexer import tokenize
def test_lexer():
    assert tokenize("x = 1 + 2") == [('ID', 'x'), ('ASSIGN', '='), ('NUMBER', '1'), ('OP', '+'), ('NUMBER', '2')]
    print("Lexer tests passed")
if __name__ == "__main__":
    test_lexer()
