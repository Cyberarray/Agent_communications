from lexer import tokenize
from parser import Parser

def test_parser():
    code = "x = 1 + 2 * 3"
    tokens = tokenize(code)
    parser = Parser(tokens)
    ast = parser.parse()
    expected = ('program', [('assign', 'x', ('binop', '+', ('num', 1), ('binop', '*', ('num', 2), ('num', 3))))])
    assert ast == expected, f"Got {ast}"

    code2 = "y = 10\ny + 5"
    tokens2 = tokenize(code2)
    parser2 = Parser(tokens2)
    ast2 = parser2.parse()
    expected2 = ('program', [('assign', 'y', ('num', 10)), ('binop', '+', ('var', 'y'), ('num', 5))])
    assert ast2 == expected2, f"Got {ast2}"

if __name__ == "__main__":
    test_parser()
    print("Parser tests passed!")
