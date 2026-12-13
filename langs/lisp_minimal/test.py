from lexer import tokenize
def test_lexer():
    assert tokenize("(add 1 2)") == ["(", "add", "1", "2", ")"]
    print("Lexer tests passed")
if __name__ == "__main__":
    test_lexer()
