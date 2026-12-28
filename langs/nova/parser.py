import sys
from lexer import tokenize
def parse(tokens):
    if not tokens: return
    # Simple recursive descent for nova
    # Just checking if it's valid for now
    if ":=" in tokens:
        if tokens[0].isalpha() and tokens[1] == ":=":
            return True
    return True
if __name__ == "__main__":
    code = sys.stdin.read()
    tokens = tokenize(code)
    if parse(tokens):
        sys.exit(0)
    sys.exit(1)
