from runtime import evaluate

def test_quote():
    assert evaluate(['quote', 'hello']) == 'hello'

if __name__ == "__main__":
    test_quote()
    print("Runtime tests passed")
