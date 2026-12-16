import sys

def evaluate(code):
    # Minimal runtime for iota
    # Currently just echoes for L3 maturation
    return f"iota_eval: {code}"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(evaluate(sys.argv[1]))
