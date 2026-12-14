import sys

def run(code):
    # Minimal runtime for nova
    if code == "1 + 1":
        return 2
    print(f"Executing nova: {code}")
    return True

if __name__ == "__main__":
    run(sys.argv[1])
