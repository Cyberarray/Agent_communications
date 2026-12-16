import runtime
def test_eval():
    assert runtime.evaluate("1") == "iota_eval: 1"
    print("test_suite passed")

if __name__ == "__main__":
    test_eval()
