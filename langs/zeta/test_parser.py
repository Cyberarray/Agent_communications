from parser import parse
def test():
    assert parse(["x", "=", "10"])["type"] == "program"
    print("Parser tests passed")
if __name__ == "__main__":
    test()
