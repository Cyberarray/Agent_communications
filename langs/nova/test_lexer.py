from lexer import tokenize
def test():
    assert tokenize("123 abc") == [('NUMBER', '123'), ('ID', 'abc')]
if __name__ == "__main__":
    test()
