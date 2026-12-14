import re

class NovaParser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def parse(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None
