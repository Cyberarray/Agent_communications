from parser import parse
def test():
    assert parse([('NUMBER', '123')]) == {"type": "program", "body": [('NUMBER', '123')]}
if __name__ == "__main__":
    test()
