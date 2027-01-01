from parser import parse
def test_parse():
    assert parse(['x', ':=', '1']) == {"type": "program", "body": ['x', ':=', '1']}
test_parse()
