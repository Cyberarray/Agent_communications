from parser import parse
def test_parse():
    tokens = ['(', 'add', '1', '2', ')']
    assert parse(tokens) == ['add', '1', '2']
    print("Test passed")
if __name__ == "__main__":
    test_parse()
