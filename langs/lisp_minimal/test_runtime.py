from runtime import evaluate

def test_add():
    assert evaluate(['add', 1, 2]) == 3
    print("test_add passed")

if __name__ == "__main__":
    test_add()
