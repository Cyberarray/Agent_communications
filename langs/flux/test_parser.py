from lexer import tokenize
from parser import Parser
def test_simple():
    p = Parser(tokenize("1 + 2 * 3"))
    assert p.parse() == ('binop', '+', ('num', 1), ('binop', '*', ('num', 2), ('num', 3)))
if __name__ == "__main__":
    test_simple()
    print("Tests passed")
