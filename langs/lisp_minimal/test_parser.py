from parser import parse
def test_parser():
    tokens = ["(", "add", "1", "2", ")"]
    ast = parse(tokens)
    assert ast == ["add", "1", "2"]
    print("Parser tests passed")
if __name__ == "__main__":
    test_parser()
