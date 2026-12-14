from langs.nova.parser import parse

def test_parse():
    assert parse("(add 1 2)") == ['add', '1', '2']
    assert parse("(list (a 1) (b 2))") == ['list', ['a', '1'], ['b', '2']]
    print("Parser test passed")

if __name__ == "__main__":
    test_parse()
