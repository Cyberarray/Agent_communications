from lexer import tokenize
def test_lexer():
    assert tokenize("(a 1)") == ['(', 'a', '1', ')']
    print("Lexer tests passed")
if __name__ == "__main__":
    test_lexer()
