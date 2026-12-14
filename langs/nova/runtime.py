import sys

def run(code):
    # Minimal runtime for nova
    print(f"Executing nova: {code}")
    return True

if __name__ == "__main__":
    run(sys.argv[1])
