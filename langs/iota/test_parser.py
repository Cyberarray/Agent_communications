from parser import parse
from lexer import tokenize
def test_parser():
    assert parse(tokenize("(a 1)")) == ['a', '1']
    print("Parser tests passed")
if __name__ == "__main__":
    test_parser()
