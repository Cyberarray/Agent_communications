from lexer import tokenize
def test():
    assert tokenize("x = 10") == ["x", "=", "10"]
    print("Lexer tests passed")
if __name__ == "__main__":
    test()
