from parser import parse_program

def test_parser():
    assert parse_program("(add 1 2)") == [['add', '1', '2']]
    assert parse_program("(define x 10)") == [['define', 'x', '10']]
    print("Parser tests passed")

if __name__ == "__main__":
    test_parser()
