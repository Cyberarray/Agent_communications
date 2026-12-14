from runtime import evaluate

def test_runtime():
    assert evaluate(['quote', 'hello']) == 'hello'
    assert evaluate(['+', 1, 2]) == 3
    print("All tests passed!")

if __name__ == "__main__":
    test_runtime()
