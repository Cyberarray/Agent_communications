from parser import parse_program

def test_basic_parse():
    code = "(add 1 2)"
    result = parse_program(code)
    assert result == ['add', '1', '2']
    print("test_basic_parse passed")

if __name__ == "__main__":
    test_basic_parse()
