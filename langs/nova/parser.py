import sys
from lexer import tokenize

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def parse(self):
        # Minimal parser implementation for Nova
        if not self.tokens:
            return None
        return {"type": "program", "body": self.tokens}

if __name__ == "__main__":
    code = "nova_start"
    tokens = tokenize(code)
    parser = Parser(tokens)
    print(parser.parse())
