from runtime import execute
def test_execution():
    assert execute("test_program") == True
if __name__ == "__main__":
    test_execution()
    print("Level 3 test passed.")
