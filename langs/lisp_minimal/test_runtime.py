from runtime import evaluate

def test_eval():
    assert evaluate(['+', 1, 2]) == 3
    assert evaluate(['-', 10, 4]) == 6
    print("Runtime tests passed")

if __name__ == "__main__":
    test_eval()
