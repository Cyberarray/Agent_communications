from parser import NovaParser
def test_parser():
    parser = NovaParser(["token1"])
    assert parser.parse() == "token1"
    print("Parser test passed")
if __name__ == "__main__":
    test_parser()
