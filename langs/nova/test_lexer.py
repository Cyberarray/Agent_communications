from lexer import tokenize
def test_tokenize():
    assert tokenize("x := 1 + 2") == ['x', ':=', '1', '+', '2']
test_tokenize()
