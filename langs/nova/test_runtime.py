from runtime import evaluate

def test_add():
    ast = {'type': 'add', 'left': {'type': 'number', 'value': 1}, 'right': {'type': 'number', 'value': 2}}
    assert evaluate(ast) == 3

def test_sub():
    ast = {'type': 'sub', 'left': {'type': 'number', 'value': 5}, 'right': {'type': 'number', 'value': 2}}
    assert evaluate(ast) == 3

if __name__ == "__main__":
    test_add()
    test_sub()
    print("All runtime tests passed.")
